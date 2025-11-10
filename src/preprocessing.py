import re
from bs4 import BeautifulSoup
import nltk
nltk.download("punkt")
nltk.download("stopwords")
from nltk.corpus import stopwords

STOPWORDS = set(stopwords.words("portuguese"))

def clean_html(html_text: str) -> str:
    if not html_text:
        return ""
    soup = BeautifulSoup(html_text, "lxml")
    text = soup.get_text(separator=" ")
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def simple_normalize(text: str) -> str:
    text = re.sub(r'http\S+', '', text)  # remove urls
    text = re.sub(r'[^A-Za-zÀ-ÿ0-9.,;:()\-\'\"% ]+', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text
