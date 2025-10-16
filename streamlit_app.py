import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import re

st.set_page_config(page_title="COVID-19 Metadata Explorer", layout="wide")

st.title("🦠 COVID-19 Research Metadata Explorer")
st.markdown("Explore trends in COVID-19 publications using a sample of scientific paper metadata.")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("metadata_sample.csv", low_memory=False)
    df['journal'] = df['journal'].fillna('Unknown')
    df_clean = df.dropna(subset=['title', 'publish_time']).copy()
    df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')
    df_clean['year'] = df_clean['publish_time'].dt.year
    df_clean['abstract'] = df_clean['abstract'].fillna('')
    df_clean['abstract_word_count'] = df_clean['abstract'].apply(lambda x: len(x.split()))
    return df_clean

df_clean = load_data()

# Sidebar filter
year_filter = st.sidebar.slider("Filter by Year", int(df_clean['year'].min()), int(df_clean['year'].max()), (2020, 2022))
filtered_df = df_clean[df_clean['year'].between(year_filter[0], year_filter[1])]

# Top journals
st.subheader("📚 Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10,6))
ax.barh(top_journals.index, top_journals.values, color='teal')
ax.set_xlabel("Number of Papers")
ax.set_title("Top Journals Publishing COVID-19 Research")
st.pyplot(fig)

# Abstract word count
st.subheader("📝 Abstract Word Count Distribution")
fig2, ax2 = plt.subplots(figsize=(10,6))
ax2.hist(filtered_df['abstract_word_count'], bins=30, color='orange')
ax2.set_xlabel("Word Count")
ax2.set_ylabel("Number of Papers")
ax2.set_title("Distribution of Abstract Lengths")
st.pyplot(fig2)

# Title word frequency
st.subheader("🔤 Top Title Words")
title_text = ' '.join(filtered_df['title'].dropna().astype(str)).lower()
words = re.findall(r'\b\w+\b', title_text)
word_freq = Counter(words)
top_words = word_freq.most_common(20)
word_labels, word_counts = zip(*top_words)
fig3, ax3 = plt.subplots(figsize=(12,6))
ax3.bar(word_labels, word_counts, color='slateblue')
ax3.set_xticklabels(word_labels, rotation=45, ha='right')
ax3.set_ylabel("Frequency")
ax3.set_title("Top 20 Words in COVID-19 Paper Titles")
st.pyplot(fig3)

st.success("✅ Analysis complete!")