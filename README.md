# Personal News Digest Agent

## Project Overview
Personal News Digest Agent is an AI-powered news automation project that fetches the latest Artificial Intelligence and Data Science news, cleans the data, generates AI summaries, categorizes articles, and displays them through an interactive Streamlit dashboard.

## Features
- Fetches news using Google News RSS feeds.
- Cleans and removes duplicate articles.
- Generates summaries using Google Gemini API.
- Automatically categorizes news articles.
- Provides a Streamlit dashboard.
- Supports searching and filtering news by category.
- Automates daily news fetching using Windows Task Scheduler.

## Technologies Used
- Python
- Pandas
- Requests
- Feedparser
- BeautifulSoup
- Google Gemini API
- Streamlit
- Python-dotenv

## Project Structure
```text
Personal_News_Digest_Agent/
│
├── fetch_news.py
├── app.py
├── dashboard.py
├── cleaned_news.csv
├── news_with_ai_summaries.csv
├── run_news.bat
├── .env
├── .gitignore
└── README.md
```

## How to Run

1. Clone this repository.
2. Install the required packages:
   `pip install -r requirements.txt`
3. Create a `.env` file and add your Google Gemini API key:
   `GOOGLE_API_KEY=your_api_key`
4. Run the news fetching script:
   `python fetch_news.py`
5. Run the AI processing script:
   `python app.py`
6. Launch the dashboard:
   `python -m streamlit run dashboard.py`

## Dashboard
The dashboard displays news articles, AI-generated summaries, category filters, and keyword search.

## Author
Data Science and AI Enthusiast