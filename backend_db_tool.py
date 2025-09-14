# pip install langgraph-checkpoint-sqlite
# pip install langgraph
# pip install langchain
# pip install langchain_openai
# pip install dotenv
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.sqlite import SqliteSaver
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage
from typing import TypedDict, Annotated
from dotenv import load_dotenv
import sqlite3

load_dotenv()

llm = ChatOpenAI(model='gpt-4o-mini')

# Create Class
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

def chat_node(state: ChatState) -> ChatState:
    messages = state['messages']
    response = llm.invoke(messages)
    return {'messages': response}

# Create graph
graph = StateGraph(ChatState)

# Add node/s
graph.add_node('chat_node', chat_node)

# Add edge/s
graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)

# Create sqlite database
connection = sqlite3.connect(database='chatbot.db', check_same_thread=False)      # Since we need to use multiple threads so it is set to False

# Create table for storing conversation titles
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS conversation_titles (
    thread_id TEXT PRIMARY KEY,
    title TEXT
)
""")
connection.commit()

# function to save title to DB
def save_conversation_title(thread_id: str, title: str):
    cursor.execute(
        "INSERT OR REPLACE INTO conversation_titles (thread_id, title) VALUES (?, ?)",
        (thread_id, title)
    )
    connection.commit()

def delete_all_threads():
    # Delete from checkpoint table (used by LangGraph SQLite saver)
    cursor.execute("DELETE FROM checkpoints")
    # Delete from conversation_titles table
    cursor.execute("DELETE FROM conversation_titles")
    connection.commit()

# Checkpointer
checkpointer = SqliteSaver(conn=connection)

# Compile the graph
chatbot = graph.compile(checkpointer=checkpointer)

def retrieve_all_threads():
    unique_thread_ids = set()                                                        # here 'set' is used to get the unique thread id (no duplicates)
    for checkpoint in checkpointer.list(None):                                       # To get all the checkpoints from the database using 'None'
        thread_id = checkpoint.config['configurable']['thread_id']
        unique_thread_ids.add(thread_id)                                             # Add the thread ID to the set

    # Get titles from the DB
    cursor.execute("SELECT thread_id, title FROM conversation_titles")
    rows = cursor.fetchall()
    title_lookup = {row[0]: row[1] for row in rows}

    # Build the list of dicts expected by frontend
    thread_list = []
    for thread_id in unique_thread_ids:
        name = title_lookup.get(thread_id, thread_id)                                # fallback to thread_id
        thread_list.append({'id': thread_id, 'name': name})

    # Return as list of dicts with dummy name
    return thread_list

# test
# response = chatbot.invoke(
#              {'messages': [HumanMessage(content='My name is Ramakant?')]},
#                config= {'configurable': {'thread_id': 'thread-1'}}
#             )

# print(response.messages)