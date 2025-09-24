import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

df = pd.read_csv('metadata_cleaned.csv')

st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

year_min = int(df['year'].min())
year_max = int(df['year'].max())
year_range = st.slider("Select Year Range", year_min, year_max, (year_min, year_max))
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.subheader("Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color='skyblue')
st.pyplot(fig)

st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
ax2.barh(top_journals.index, top_journals.values, color='green')
st.pyplot(fig2)

st.subheader("Word Cloud of Paper Titles")
text = " ".join(title for title in filtered_df['title'].dropna())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
fig3, ax3 = plt.subplots(figsize=(10,5))
ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis('off')
st.pyplot(fig3)

st.subheader("Sample Data")
st.dataframe(filtered_df.head(10))
