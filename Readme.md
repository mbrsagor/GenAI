# LangChain Generative AI Projects

> Examples and small applications built with LangChain and LangGraph. The repository covers basic chat, structured content generation, real-time search and weather, and email automation.

## Projects

| Project | Description | Main technologies |
| --- | --- | --- |
| `basic_langchain.ipynb` | Introduction to LangChain concepts and examples | LangChain, Jupyter |
| `projects/00_qna_bot` | General-purpose Streamlit chatbot | Groq, LangChain |
| `projects/01_blog_generator` | Generates an outline, draft, and polished blog post | Groq, LangChain chains, Streamlit |
| `projects/02_search_weather_agent` | Conversational Google search and real-time weather agent | LangGraph agent, Nimble, OpenWeatherMap |
| `projects/03_email_agent` | Conversational email drafting and Gmail sending agent | LangGraph agent, Gmail SMTP |

## Prerequisites

- Python 3.10 or newer
- A Groq API key
- API keys for the optional services used by a specific project

## Setup

Clone the repository:

```bash
git clone https://github.com/mbrsagor/GenAI.git
cd GenAI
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

Create a `.env` file in the repository root. The variables required by all Groq-powered applications are:

```dotenv
GROQ_API_KEY=your_groq_api_key
MODEL=your_groq_model_name
```

Example model names include `openai/gpt-oss-20b`. Use the model name supported by your Groq account.

## Project Environment Variables

For the search and weather agent:

```dotenv
NIMBLE_API_KEY=your_nimble_api_key
WEATHER_API_KEY=your_openweathermap_api_key
```

For the email agent:

```dotenv
SENDER_EMAIL=your_gmail_address
EMAIL_PASSWORD=your_gmail_app_password
SMTP_PORT=587
```

Do not use a regular Gmail password unless Gmail SMTP is configured to accept it. Use a Gmail app password where app passwords are required. Never commit `.env` or API credentials to source control.

## Run the Applications

Run each Streamlit app from the repository root:

```bash
# General-purpose Q&A chatbot
streamlit run projects/00_qna_bot/app.py

# Blog outline, draft, and polish workflow
streamlit run projects/01_blog_generator/app.py

# Google search and real-time weather agent
streamlit run projects/02_search_weather_agent/app.py

# Conversational email agent
streamlit run projects/03_email_agent/app.py
```

Open the local URL printed by Streamlit.

## Run the Notebook

```bash
jupyter notebook basic_langchain.ipynb
```

## Repository Structure

```text
LangChain/
├── basic_langchain.ipynb
├── projects/
│   ├── 00_qna_bot/
│   ├── 01_blog_generator/
│   ├── 02_search_weather_agent/
│   └── 03_email_agent/
├── requirements.txt
├── Readme.md
└── .gitignore
```

## Notes

- Environment variables are loaded with `python-dotenv`.
- The agent projects use LangGraph-style agent execution and in-process chat memory.
- The email agent sends through Gmail SMTP and should be tested carefully before use.

> Source: https://www.youtube.com/watch?v=Ef3u0NSkafc
