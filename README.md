# College FAQ Chatbot

A simple Streamlit chatbot that matches a student's question to FAQ keywords stored in a JSON file.

## Features
- Chat-style interface.
- FAQ matching using basic keyword overlap.
- FAQ content stored separately in `data/faqs.json`.
- Example questions and clear-chat option.
- Safe fallback when no matching answer is found.

## Run locally
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. In the terminal, run:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Customize
Edit `data/faqs.json` to add accurate questions, keywords, and answers for your own college. Verify all official details before publishing.

## Note
This is a rule-based FAQ chatbot, not a generative AI model. It uses sample generic responses and should not be described as an advanced AI/LLM chatbot.
