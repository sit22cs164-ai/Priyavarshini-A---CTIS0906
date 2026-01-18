import nltk
from nltk.chat.util import Chat, reflections

# -----------------------------
# CHATBOT PATTERNS & RESPONSES
# -----------------------------
pairs = [
    [
        r"hi|hello|hey",
        ["Hello! How can I help you today?", "Hi there! What can I do for you?"]
    ],
    [
        r"what is your name ?",
        ["I am an AI Chatbot built using NLP."]
    ],
    [
        r"how are you ?",
        ["I'm doing great! How about you?"]
    ],
    [
        r"what can you do ?",
        ["I can answer simple questions using Natural Language Processing."]
    ],
    [
        r"(.*) your creator ?",
        ["I was created using Python and NLP libraries."]
    ],
    [
        r"bye|exit|quit",
        ["Goodbye! Have a great day 😊"]
    ],
    [
        r"(.*)",
        ["Sorry, I didn't understand that. Can you rephrase?"]
    ]
]

# -----------------------------
# CREATE CHATBOT
# -----------------------------
chatbot = Chat(pairs, reflections)

# -----------------------------
# RUN CHATBOT
# -----------------------------
print("🤖 NLP Chatbot is running...")
print("Type 'bye' to exit\n")

chatbot.converse()
