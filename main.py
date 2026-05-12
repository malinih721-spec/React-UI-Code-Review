from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import requests
from dotenv import load_dotenv
import os
import datetime

# -------------------------------
# LOAD ENV VARIABLES
# -------------------------------
load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# -------------------------------
# FASTAPI APP
# -------------------------------
app = FastAPI()

# -------------------------------
# CORS
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# STORE DOCUMENTS
# -------------------------------
documents = []

# -------------------------------
# FILE UPLOAD API
# -------------------------------
@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):

    content = await file.read()

    text = content.decode("utf-8")

    # Store uploaded text
    documents.append({
        "filename": file.filename,
        "page_content": text
    })

    return {
        "message": "File uploaded successfully"
    }

# -------------------------------
# REVIEW FUNCTION
# -------------------------------
def review_code(query, docs):

    context = "\n".join(
        list(set([d["page_content"] for d in docs]))
    )

    if query.strip() == "":
        return "Please enter a question."

    prompt = f"""
You are a React UI code reviewer.

Analyze the following React code.

User Question:
{query}

React Code:
{context}

Provide:
1. Issues found
2. Performance problems
3. React best practices
4. Suggestions
5. Final summary
"""

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "deepseek/deepseek-chat-v3-0324",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
    )

    result = response.json()

    return result["choices"][0]["message"]["content"]

# -------------------------------
# ASK API
# -------------------------------
@app.post("/ask/")
async def ask_question(query: str):

    answer = review_code(query, documents)

    # Logging
    with open("review_logs.txt", "a") as log:

        log.write(f"\n[{datetime.datetime.now()}]\n")
        log.write(f"Question: {query}\n")
        log.write("Answer Generated\n")

    return {
        "response": answer
    }

# -------------------------------
# ROOT API
# -------------------------------
@app.get("/")
def home():
    return {
        "message": "React UI Review Bot API Running"
    }