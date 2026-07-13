# AI Chatbot

An AI-powered chatbot built using Python, Streamlit, and Ollama. The chatbot provides conversational responses using a local LLM and includes user authentication, chat history, and PDF-based document support.

## Features

- AI chatbot using Ollama
- User Login & Registration
- Chat History
- SQLite Database
- PDF Reader
- Retrieval-Augmented Generation (RAG)
- Streamlit Web Interface

## Technologies Used

- Python 3.12
- Streamlit
- Ollama
- SQLite
- bcrypt
- PyPDF
- Git & GitHub

## Project Structure

```
python-chatbot/
│── app.py
│── chatbot.py
│── auth.py
│── database.py
│── login.py
│── pdf_reader.py
│── rag.py
│── chatbot.db
│── uploads/
│── README.md
```

## Installation

1. Clone the repository

```bash
git clone https://github.com/vinay-kumar-sk/AI-Chatbot.git
```

2. Go to the project folder

```bash
cd AI-Chatbot
```

3. Create a virtual environment

```bash
python -m venv venv
```

4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies

```bash
pip install streamlit ollama bcrypt pypdf
```

6. Make sure Ollama is running.

7. Download a model

```bash
ollama pull llama3.2
```

8. Run the application

```bash
streamlit run app.py
```

## Future Improvements

- Voice Chat
- Image Upload
- Multiple AI Models
- Cloud Deployment
- Better UI Design

## Author

**Vinay Kumar S K**

GitHub: https://github.com/vinay-kumar-sk
