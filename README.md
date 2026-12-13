# InterviewIQ – AI-Powered Interview Intelligence

InterviewIQ is a college-ready mock interview practice web app. It serves role-based technical questions, evaluates written answers against a transparent keyword/concept rubric, stores practice history in SQLite, and gives actionable feedback.

## Important note about the evaluator
The starter version uses a local, explainable NLP-style rubric (keyword coverage, answer depth, and structure). It does **not** call an external generative AI model, and its score is a practice indicator rather than a definitive measure of interview ability. The project is structured so a Gemini/OpenAI API evaluator can be added later.

## Features
- Role-based interview setup: Software Developer, Python Developer, Data Analyst
- Topic selection and difficulty selection
- Random technical question selection
- Written answer submission and rubric-based evaluation
- Score, matched concepts, missing concepts, and improvement feedback
- SQLite practice history and average score dashboard
- Clear-history option

## Run on macOS
1. Install Python 3 if needed: `python3 --version`
2. Open Terminal and enter the project folder:
   ```bash
   cd ~/Desktop/InterviewIQ
   ```
   (If you extracted it elsewhere, use that folder path.)
3. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app:
   ```bash
   python app.py
   ```
6. Open `http://127.0.0.1:5000` in your browser.

## Project structure
```text
InterviewIQ/
├── app.py
├── evaluator.py
├── questions.py
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── setup.html
│   ├── answer.html
│   ├── result.html
│   └── history.html
└── static/
    └── style.css
```

## Suggested future enhancements
- Add an LLM API for semantic feedback and follow-up questions.
- Add speech-to-text and timed spoken interviews.
- Add authentication and per-student profiles.
- Add resume-based question generation.
- Add charts for topic-wise progress and exportable reports.

## Academic demonstration flow
1. Open the dashboard.
2. Start a mock interview and choose a role/topic.
3. Answer the displayed technical question.
4. Show the score, matched/missing concepts, and feedback.
5. Open Practice History to show saved attempts and average score.

## Limitations
- The built-in evaluator checks expected concepts and answer structure; it does not fully understand meaning or verify factual correctness.
- The app is a local prototype and is not production-hardened for public deployment.
