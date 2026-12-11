import os
from dotenv import load_dotenv
from google import genai
import pandas as pd
import time

load_dotenv()

# connect to gemini
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)



# Generate response

df = pd.read_csv("news_with_ai_summaries.csv")
print("total article:",len(df))
print(df[["title","summary"]].head())


# summaries all news articals
df["category"] = ""

for index, article in df.iterrows(): 

    prompt = f"""
    Classify this news article into ONLY ONE category:
    AI, Data Science, Technology, Business, Other.

    Title: {article['title']}

    Summary: {article['ai_summary']}

    Return only the category name.
    """
    for attempt in range(3):
        try:

            # Send news prompt to Gemini

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )
            category = response.text.strip()
            df.at[index,"category"] = category
            print(f"Article {index + 1}: {category}")
            break
        except Exception as error:
            print(f"Attempt {attempt + 1} failed:", error)


            if attempt < 2:
                time.sleep(5)

            else:
                df.at[index, "ai_summary"] = "Summary unavailable"


# save result
df.to_csv("news_with_ai_summaries.csv", index=False)

print("\nSummarization test completed!")


print(df[["title", "category"]].head(10))