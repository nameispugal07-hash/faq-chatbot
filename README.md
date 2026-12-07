# Task 2: FAQ Chatbot

A chatbot that answers frequently asked questions by matching the user's question to the most similar FAQ.
Topic: **LearnHub**, an online course platform (12 FAQs).

## Approach
1. **Collect FAQs** - `faqs.json` stores each question, its answer and alternate phrasings (`variants`).
2. **Preprocess (NLTK)** - lowercase, remove punctuation, tokenize (`RegexpTokenizer`), remove stopwords, stem (`PorterStemmer`).
3. **Match** - TF-IDF vectors (unigrams + bigrams, scikit-learn) and **cosine similarity** between the user question and every FAQ phrasing.
4. **Respond** - return the answer of the best match; if the similarity is below the threshold (0.25), reply with a fallback message.
5. **Chat UI (optional)** - Flask web app (`app.py`) with a simple chat interface.

## Project structure
| File | Purpose |
|---|---|
| `chatbot.py` | Preprocessing, matching and terminal chat |
| `faqs.json` | FAQ dataset |
| `app.py` | Flask web chat UI |
| `test_chatbot.py` | Runs sample questions |
| `sample_output.txt` | Output of the sample run |
| `requirements.txt` | Dependencies |

## How to run
```bash
pip install -r requirements.txt
python chatbot.py        # terminal chatbot
python app.py            # web UI -> http://127.0.0.1:5000
python test_chatbot.py   # sample test questions
```

## Sample conversation
```
You    : can i get my money back
FAQ Bot: Yes. You can request a full refund within 7 days of purchase if you have completed less than 20% of the course.

You    : what is the weather today
FAQ Bot: Sorry, I couldn't find an answer to that. Try rephrasing or contact support.
```

## Limitations and future work
- TF-IDF matches words, not meaning; adding `variants` improves coverage. Sentence embeddings (e.g., SBERT) would handle synonyms better.
- Single-turn only; no conversation memory.
