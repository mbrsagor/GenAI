# LangChain Generative AI Projects

A collection of Python experiments and applications built with LangChain and LangGraph for generative AI workflows. The repository includes a basic LangChain notebook and small applications that use large language models.

## Projects

- `basic_langchain.ipynb` - introductory LangChain examples
- `projects/00_qna_bot/` - a Streamlit chat application powered by Groq
- `projects/01_blog_generator/` - reserved for a blog generation application

## Prerequisites

- Python 3.10 or newer
- A Groq API key
- Optional API keys for other providers or services used in future experiments

## Setup

Clone the repository and enter the project directory:

```bash
git clone <repository-url>
cd LangChain
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Create a `.env` file in the repository root and add the required API keys:

```dotenv
GROQ_API_KEY=your_groq_api_key

# Add provider keys only when needed
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Never commit `.env` or API keys to source control.

## Run the Q&A Bot

```bash
streamlit run projects/00_qna_bot/app.py
```

Open the local URL printed by Streamlit, then enter a question in the chat box.

## Run the Notebook

```bash
jupyter notebook basic_langchain.ipynb
```

## Repository Structure

```text
LangChain/
|-- basic_langchain.ipynb
|-- projects/
|   |-- 00_qna_bot/
|   |   `-- app.py
|   `-- 01_blog_generator/
|-- requirements.txt
`-- Readme.md
```

## Notes

- API keys are loaded from environment variables with `python-dotenv`.
- Virtual environments, `.env` files, caches, notebooks checkpoints, coverage output, and IDE files are ignored by Git.