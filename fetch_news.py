import requests
import feedparser
import pandas as pd
from bs4 import BeautifulSoup

news_sources = {
    "AI News":
    "https://news.google.com/rss/search?q=artificial+intelligence&hl=en-IN&gl=IN&ceid=IN:en",

    "Data Science News":
    "https://news.google.com/rss/search?q=data+science&hl=en-IN&gl=IN&ceid=IN:en"
}

# step2 create an empty list
all_news = []

# step 3 fatch news from each source
for source, url in news_sources.items():
    print(f"\n faatching news from {source}")


    try:
            
        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=30
        )

        print("Status Code:", response.status_code)

        if response.status_code == 200:
            feed = feedparser.parse(response.content)
            print("Articles found:", len(feed.entries))

        else:
            print("Server response:", response.text[:300])
            continue

        # Extract articles
        for article in feed.entries[:10]:
            news = {
                "source": source,
                "title": article.get("title", ""),
                "summary": article.get("summary", ""),
                "link": article.get("link", ""),
                "published": article.get("published", "")
            }

            all_news.append(news)

    except requests.RequestException as error:
        print(f"Error fetching {source}: {error}")

# display collected news
print("\n Total news :",len(all_news))
for index, news in enumerate(all_news,start=1):
    print(f"\nNews {index}")
    print("Source:", news["source"])
    print("Title:", news["title"])
    print("Summary:", news["summary"])
    print("Link:", news["link"])
    print("Published:", news["published"])
    print("-" * 60)

# conver news into dataframe
df = pd.DataFrame(all_news)

print(df.head())
df.drop_duplicates(subset="title",inplace=True)
print("\n total rows",len(df))

# clean html tags from summries
df["summary"] = df["summary"].apply(
    lambda x:BeautifulSoup(x,"html.parser").get_text()
)

print("\n cleaned sumries")
print(df["summary"].head())

# step4 handle missing value
df["summary"] = df["summary"].fillna("no summry availble")
print(df.isnull().sum())
print(len(df))

# step 5 save cleaned data
df.to_csv("cleaned_news.csv",index=False)
print("\n saved csv file")