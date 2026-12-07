"""Run: python test_chatbot.py  -> prints sample Q&A (used for the screenshot/report)."""
from chatbot import FAQChatbot

bot = FAQChatbot()
tests = ["how to reset my password", "can i get my money back", "do you take UPI payments",
         "will i get a certificate", "can I watch lessons without internet",
         "how do I talk to support", "what is the weather today"]
for q in tests:
    ans, matched, score = bot.get_answer(q)
    print(f"You    : {q}\nFAQ Bot: {ans}\n         [matched: {matched} | score={score:.2f}]\n")
