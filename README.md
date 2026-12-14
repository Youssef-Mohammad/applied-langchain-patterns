# LangChain Crash Course — Practice & Projects

My notes, code, and Streamlit apps from following **LangChain Crash Course for Beginners** by Rishab Kumar (freeCodeCamp.org):  
`http://www.youtube.com/watch?v=lG7Uxts9SXs`

---

## Course Sections & Timestamps

* **Intro to LangChain** (`00:00:00`) — Core concepts: LLMs/components, prompt templates, chains, agents, and indexes
* **Requirements & Setup** (`00:03:19`) — Python environment, OpenAI API key, and `.env` setup
* **Project 1: Pets Name Generator** (`00:05:04`) — `OpenAI` temperature tuning, `PromptTemplate`, `LLMChain`, and a Streamlit sidebar UI
* **Agents in LangChain** (`00:28:41`) — ReAct zero-shot reasoning with `wikipedia` and `llm-math` tools
* **Project 2: YouTube Assistant** (`00:35:54`) — Transcript loading, `RecursiveCharacterTextSplitter` chunking, `FAISS` vector similarity search, and Q&A grounded in video transcripts
* **Wrap-Up & API Costs** (`01:01:44`) — Token limits, cost tracking, and handling user-supplied API keys in public Streamlit apps

---

## Repository Layout

```text
langchain-crash-course/
├── pets-name-generator/
│   ├── main.py                # Streamlit UI for pet type and color inputs
│   └── langchain_helper.py    # PromptTemplate + chain logic and ReAct agent demo
├── youtube-assistant/
│   ├── main.py                # Streamlit form for YouTube URL and question input
│   └── langchain_helper.py    # Transcript loader, chunking, FAISS index, and Q&A chain
├── .env.example               # Environment variable template
├── requirements.txt
└── README.md
