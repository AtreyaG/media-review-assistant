## Overview
The **Media Review Recommendation System** is an AI-powered tool that searches, crawls, and analyzes online reviews of movies, video games, and books.  
It aggregates critic opinions, summarizes pros and cons, and provides nuanced recommendations tailored to what the user may be looking for — without giving a simple "yes" or "no" answer.

## Features
- 🔍 **Web Search & Crawling** – Automatically finds relevant review and summary URLs using APIs like Serper.dev.  
- 📄 **Content Scraping** – Extracts review text from trusted domains (e.g., IGN, Rotten Tomatoes, Metacritic, Gamespot).  
- 🧠 **AI Analysis** – Uses LLMs to summarize consensus, highlight strengths/weaknesses, and make recommendations.  
- 💾 **Caching System** – Implements persistent semantic caching with ChromaDB to avoid redundant requests and speed up results.  
- ⚡ **Extensible Graph Workflow** – Built with [LangGraph](https://github.com/langchain-ai/langgraph) for modular processing steps.

## Tech Stack
- **Python 3.12+**
- [LangChain](https://www.langchain.com/) & [LangGraph](https://github.com/langchain-ai/langgraph)
- [ChromaDB](https://www.trychroma.com/) – persistent vector storage for semantic cache  
- [Serper.dev](https://serper.dev/) – Google Search API  
- [Crawl4Ai](https://docs.crawl4ai.com/) – web crawling & scraping  
- **OpenAI GPT Models** for LLM-powered analysis

## Setup
1. **Clone the repo:**
   ```bash
   git clone https://github.com/yourusername/media-review-assistant.git
   cd media-review-assistant

2. **Install dependencies**
    ```bash
    pip install -r requirements.txt

3. **Setup environment varibales in a .env file**
    ```ini
    OPENAI_API_KEY=your_openai_api_key
    SERPER_API_KEY=your_serper_api_key
    
4. **Run the application**
    ```bash
    streamlit run app.py