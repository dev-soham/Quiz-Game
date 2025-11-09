# Python Quiz Game

A command-line quiz experience built with Python. Questions are loaded from a JSON file, presented in random order, and scored with instant feedback.

## Features

- Loads multiple-choice questions from `data/questions.json`
- Shuffles questions and answer options on every run
- Validates user input and gives immediate feedback (`` / ``)
- Displays final score and percentage
- Graceful error handling for missing or malformed data files

## Getting Started

1. **Install Python 3.10+** (3.12 recommended).
2. **Run the quiz:**

   ```bash
   python quiz_game.py
   ```

   To use a different question file:

   ```bash
   python quiz_game.py path/to/your/questions.json
   ```

3. **Answer questions** by entering the option letter shown on screen.

## Managing Questions

Questions live in `data/questions.json` and follow this structure:

```json
[
  {
    "question": "What is the capital of India?",
    "options": ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"],
    "answer": "B"
  }
]
```

- Add, remove, or edit entries without touching the Python code.
- Option strings can include their letter prefixes (`A.` / `B.` ...) for readability.
- The `answer` field may be the option letter or the exact option text.

## Customization Ideas

- Disable option shuffling by changing the `shuffle_options` argument in `present_quiz()`.
- Extend `data/questions.json` with categories or difficulty levels and adjust the loader.
- Track score history or add timed questions by enhancing `present_quiz()`.

## Troubleshooting

- **File not found**: Ensure `data/questions.json` exists or provide a path when starting the quiz.
- **Invalid format**: Verify each question has `question`, `options`, and `answer` fields, and that options are strings.

Enjoy building your own quiz sets! 
