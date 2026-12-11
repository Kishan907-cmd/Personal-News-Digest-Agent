import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Personal News Digest Agent",
    layout="wide"
)

st.title("Personal News Digest Agent")
st.subheader("your ai  powered daily news dasgboard")
df = pd.read_csv("news_with_ai_summaries.csv")

st.write("total news articals:",len(df))

col1,col2,col3 = st.columns(3)

with col1:
    st.metric("total articals",len(df))
with col2:
    st.metric("total categaries",df["category"].nunique())
with col3:
    st.metric("Ai metrics",df["ai_summary"].notna().sum())

st.subheader("filtered news by category")
category = ["All"] + sorted(df["category"].dropna().unique().tolist())

selected_category = st.selectbox(
    "choose a category",
    category
)

if selected_category == "All":
    filtered_df = df

else:
    filtered_df = df[df["category"] == selected_category]

st.subheader("Latest News")

for index, article in filtered_df.iterrows():

    with st.container():
        st.markdown(f"### {article['title']}")

        st.caption(f"source :{article['source']}")
        st.caption(f"published:{article['published']}")

        st.write("Category:", article["category"])

        st.write("AI Summary:")
        st.write(article["ai_summary"])

        st.markdown(f"[Read Full Article]({article['link']})")

        st.divider()

st.subheader("search news")        
search_query = st.text_input("search by news title or keyword")

if search_query:
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(
            search_query,
            case = False,
            na=False
        )
    ]