````markdown
# React UI Code Review Bot

An AI-powered code review application that analyzes React UI code and provides feedback on code quality, performance, React best practices, and possible improvements.

## Features

- Upload React `.js` and `.jsx` files
- AI-powered code analysis
- Identify potential code issues
- Performance review
- React best-practice suggestions
- Improvement recommendations
- Interactive question-and-answer interface
- Review history

## Technologies Used

- Python
- Streamlit
- FastAPI
- Uvicorn
- OpenRouter API
- DeepSeek
- Requests
- Python-dotenv

## How It Works

```text
React Code
    ↓
Streamlit Interface
    ↓
FastAPI Backend
    ↓
OpenRouter API
    ↓
AI Code Analysis
    ↓
Review & Suggestions
````

The user uploads a React file and asks questions about the code. The backend sends the code and query to the AI model, which generates a structured review.

## Review Areas

The application provides feedback on:

* Code issues
* Performance
* React best practices
* Improvement suggestions
* Overall summary

## How to Run

### Clone the repository

```bash
git clone https://github.com/malinih721-spec/React-UI-Code-Review.git
cd React-UI-Code-Review
```

### Install dependencies

```bash
pip install streamlit fastapi uvicorn requests python-dotenv
```

### Configure the API key

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_api_key_here
```

### Start the backend

```bash
uvicorn main:app --reload
```

### Start the frontend

Open another terminal and run:

```bash
streamlit run app.py
```

## Example Questions

```text
What performance issues exist in this React component?
```

```text
Are there any React best-practice issues?
```

```text
How can I improve this component?
```

## Future Improvements

* Support multiple React files
* TypeScript support
* Code quality scoring
* ESLint integration
* Security analysis
* Export review reports


## Author
**Hemamalini V**


```
```
