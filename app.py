import streamlit as st                                                                 
import nltk 
import re 
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords 
from nltk.sentiment  import SentimentIntensityAnalyzer
from collections import Counter 
import matplotlib.pyplot as  plt 

nltk.download ("punkt")
nltk.download ("punkt_tab")
nltk.download ("stopwords")
nltk.download("vader_lexicon")

st.set_page_config ( page_title="Smart Text Analyzer",page_icon="TExt ANALYZEr")

from pathlib import Path
CSS_PATH = Path(__file__).parent / "style.css"

if CSS_PATH.exists():
       st.markdown(
    f"<style>{CSS_PATH.read_text()}</style>",
    unsafe_allow_html=True
)

else:
      st.error("style.css file not found!")

st.title(" smart tetx analyzer")
st.write("analyzer your text using natural languge processing.")

text=st.text_area("enter your text here:")

if st.button("analyze text"):
    if text.strip():
      clean_text = re.sub(r"[^a-zA-Z\s]", "", text.lower())
      tokens=word_tokenize(clean_text)
      stop_words=set(stopwords.words("english"))
      filtered_words=[word for word in tokens if word not in stop_words]

    frequency=Counter(filtered_words)
    analyzer=SentimentIntensityAnalyzer()
    sentiment=analyzer.polarity_scores(text)

    if sentiment["compound"] >= 0.05:
            result = "Positive"
    elif sentiment["compound"] <= -0.05:
            result = "Negative"
    else:
            result = "Neutral"

        # Display results
    st.subheader("Analysis Results")
    st.write("Word Count:", len(tokens))
    st.write("Tokens:", tokens)
    st.write("Cleaned Text:", clean_text)
    st.write("Filtered Words:", filtered_words)
    st.write("Sentiment:", result)

        # Word frequency chart
    st.subheader("Word Frequency")

    if frequency:
            words = list(frequency.keys())
            counts = list(frequency.values())

            fig, ax = plt.subplots()
            fig.patch.set_facecolor('#122640')
            ax.set_facecolor("#122640")

            ax.bar(words, counts,color="white")
            ax.set_xlabel ("Words",color="white")
            ax.set_ylabel("Frequency",color="white")
            ax.tick_params(colors="white")

            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)

            plt.xticks(rotation=45)
            st.pyplot(fig)
    else:
            st.write("No words available for the chart.")

else:
        st.warning("Please enter some text.")

