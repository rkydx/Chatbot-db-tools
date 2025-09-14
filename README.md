# LangGraph Chatbot with Streamlit & SQLite Persistence

This project demonstrates a fully functional **LLM-powered chatbot** built using [LangGraph](https://github.com/langchain-ai/langgraph), [Streamlit](https://streamlit.io/), and **SQLite for persistent conversation management**. It includes backend logic with `LangGraph` and a clean Streamlit UI frontend.

---

## Features

- Multi-turn conversation with OpenAI’s GPT model via LangGraph
- Persistent chat history stored in SQLite
- Threaded chat sessions using unique UUIDs
- Conversation titles saved for easy navigation
- Chat history retrieval via sidebar
- Supports starting new chats and clearing all data
- Fast and reactive UI with Streamlit's `chat_input()` and `chat_message()`

---

## Project Structure

```
├── backend_db_tool.py       # LangGraph logic + SQLite persistence
├── frontend_db_tool.py      # Streamlit UI + chat management
└── chatbot.db               # SQLite DB (auto-generated)
```

---

## Installation

Make sure you have Python 3.10+ installed. Then install the required packages:

```bash
pip install langgraph langgraph-checkpoint-sqlite langchain langchain_openai streamlit python-dotenv
```

---

## Environment Setup

Create a `.env` file in the root directory to store your OpenAI key:

```
OPENAI_API_KEY=your-openai-key-here
```

---

## Running the Chatbot UI

To launch the Streamlit UI:

```bash
streamlit run frontend_db_tool.py
```

Open your browser and go to `http://localhost:8501`.

---

## How It Works

### Backend (`backend_db_tool.py`)

- Defines a `ChatState` and LangGraph flow (`chat_node`) using OpenAI's GPT-4o-mini.
- Stores all message states in a persistent SQLite checkpoint (`chatbot.db`).
- Supports retrieving all conversation threads and deleting them.
- Titles are saved in a separate table for human-readable UI in the sidebar.

### Frontend (`frontend_db_tool.py`)

- Implements a clean Streamlit interface with:
  - Sidebar for chat history & new chat management
  - Main area with message bubbles
  - Streaming responses from the chatbot for smooth UX
- Saves and loads threads using UUIDs and readable titles.

---

## Tech Stack

| Component        | Technology       |
|------------------|------------------|
| LLM Engine       | OpenAI GPT (via LangChain & LangGraph) |
| Frontend UI      | Streamlit        |
| Conversation DB  | SQLite           |
| Persistence Tool | LangGraph SQLite Checkpointer |
| State Mgmt       | UUID threads + titles |

---

## Resetting Chat History

Use the **“Clear All Chats”** button in the sidebar to remove all stored threads and messages.

---

## Example Prompt

```
User: Hi, what’s the weather in Singapore today?
Assistant: [Streaming response...]
```

---

## License

MIT License

Copyright (c) 2025 Ramakant

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE. and contribute!

---