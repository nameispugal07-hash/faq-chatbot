"""FAQ Chatbot: NLTK preprocessing + TF-IDF + cosine similarity."""
import json
import re
import sys

from nltk.stem import PorterStemmer
from nltk.tokenize import RegexpTokenizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

try:  # use NLTK stopwords if downloaded, else a built-in fallback
    from nltk.corpus import stopwords
    STOPWORDS = set(stopwords.words("english"))
except Exception:
    STOPWORDS = {
        "a", "an", "the", "is", "are", "am", "was", "were", "i", "me", "my",
        "we", "you", "your", "do", "does", "did", "can", "could", "would",
        "should", "to", "of", "in", "on", "for", "and", "or", "it", "this",
        "that", "how", "what", "get", "have", "has", "be", "with", "at",
    }

# Keep negations/question-critical words out of the stopword list
STOPWORDS -= {"not", "no"}

tokenizer = RegexpTokenizer(r"[a-z0-9]+")
stemmer = PorterStemmer()


def preprocess(text: str) -> str:
    """Lowercase -> remove punctuation -> tokenize -> drop stopwords -> stem."""
    text = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    tokens = tokenizer.tokenize(text)
    tokens = [stemmer.stem(t) for t in tokens if t not in STOPWORDS]
    return " ".join(tokens)


class FAQChatbot:
    def __init__(self, faq_path="faqs.json", threshold=0.25):
        with open(faq_path, encoding="utf-8") as f:
            self.faqs = json.load(f)
        self.threshold = threshold
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2))
        # Index the main question plus alternate phrasings; remember which FAQ each row belongs to
        self.rows, texts = [], []
        for i, item in enumerate(self.faqs):
            for phrase in [item["question"]] + item.get("variants", []):
                self.rows.append(i)
                texts.append(preprocess(phrase))
        self.matrix = self.vectorizer.fit_transform(texts)

    def get_answer(self, user_question: str):
        """Return (answer, matched_question, score)."""
        cleaned = preprocess(user_question)
        if not cleaned:
            return "Please type a question.", None, 0.0
        scores = cosine_similarity(self.vectorizer.transform([cleaned]), self.matrix)[0]
        best_row = int(scores.argmax())
        best, score = self.rows[best_row], scores[best_row]
        if score < self.threshold:
            return ("Sorry, I couldn't find an answer to that. "
                    "Try rephrasing or contact support."), None, float(score)
        return (self.faqs[best]["answer"], self.faqs[best]["question"],
                float(score))


def main():
    bot = FAQChatbot()
    print("FAQ Bot: Hi! Ask me anything about LearnHub. Type 'quit' to exit.")
    while True:
        user = input("You: ").strip()
        if user.lower() in {"quit", "exit", "bye"}:
            print("FAQ Bot: Goodbye!")
            sys.exit()
        answer, matched, score = bot.get_answer(user)
        print(f"FAQ Bot: {answer}")
        if matched:
            print(f"         (matched: '{matched}', score={score:.2f})")


if __name__ == "__main__":
    main()
