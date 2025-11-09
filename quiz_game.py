import json
import random
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

QUESTION_FILE = Path(__file__).parent / "data" / "questions.json"
LETTERS = ["A", "B", "C", "D", "E", "F"]

def load_questions(filepath: Path) -> List[Dict[str, Any]]:
    try:
        with filepath.open("r", encoding="utf-8") as file:
            raw_questions = json.load(file)
    except FileNotFoundError:
        print(f"Error: Could not find questions file at '{filepath}'.", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as exc:
        print(f"Error: Failed to parse JSON: {exc}", file=sys.stderr)
        sys.exit(1)

    if not isinstance(raw_questions, list):
        print("Error: Questions file must contain a list of question objects.", file=sys.stderr)
        sys.exit(1)

    normalized = []
    for index, item in enumerate(raw_questions, start=1):
        try:
            question_text = item["question"]
            options = item["options"]
            answer = item["answer"]
        except KeyError as missing:
            print(f"Error: Question entry #{index} is missing the '{missing.args[0]}' field.", file=sys.stderr)
            sys.exit(1)

        if not isinstance(options, list) or len(options) < 2:
            print(f"Error: Question entry #{index} must include at least two options.", file=sys.stderr)
            sys.exit(1)

        try:
            parsed_options = _parse_options(options)
        except ValueError as error:
            print(f"Error: Question entry #{index} has invalid options: {error}", file=sys.stderr)
            sys.exit(1)
        correct_text = _resolve_correct_text(parsed_options, str(answer))
        if correct_text is None:
            print(
                f"Error: Could not resolve the correct answer for question entry #{index}.",
                file=sys.stderr,
            )
            sys.exit(1)

        normalized.append(
            {
                "question": question_text,
                "options": parsed_options,
                "correct_text": correct_text,
            }
        )

    if not normalized:
        print("Error: No questions were loaded from the file.", file=sys.stderr)
        sys.exit(1)

    return normalized

def _parse_options(options: List[Any]) -> List[Tuple[str, str]]:
    parsed = []
    for option in options:
        if not isinstance(option, str):
            raise ValueError("All options must be strings.")
        if "." in option:
            label, text = option.split(".", 1)
            parsed.append((label.strip().upper(), text.strip()))
        else:
            parsed.append(("", option.strip()))
    return parsed

def _resolve_correct_text(options: List[Tuple[str, str]], answer_token: str) -> Optional[str]:
    token = answer_token.strip()
    token_upper = token.upper()

    # Try match by label (A, B, ...)
    for label, text in options:
        if label and label == token_upper:
            return text

    # Fallback: try to match by the option text directly
    for _, text in options:
        if text.lower() == token.lower():
            return text

    return None

def present_quiz(questions: List[Dict[str, Any]], shuffle_options: bool = True) -> None:
    random.shuffle(questions)
    total_questions = len(questions)
    score = 0

    print("\nWelcome to the Quiz! Answer by typing the option letter (A, B, C, ...).\n")

    for idx, question in enumerate(questions, start=1):
        print(f"Question {idx}/{total_questions}:")
        print(question["question"])

        option_texts, correct_letter = _prepare_options(question["options"], question["correct_text"], shuffle_options)

        for option in option_texts:
            print(f"  {option}")

        user_choice = _prompt_for_choice(len(option_texts))

        if user_choice == correct_letter:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer was {correct_letter}.\n")

    percentage = (score / total_questions) * 100
    print("🎉 Quiz complete! 🎉")
    print(f"You scored {score} out of {total_questions} ({percentage:.1f}%).")

def _prepare_options(
    options: List[Tuple[str, str]],
    correct_text: str,
    shuffle_options: bool,
) -> Tuple[List[str], str]:
    if len(options) > len(LETTERS):
        raise ValueError("Too many options to label; please reduce the number of choices.")

    working = options.copy()
    if shuffle_options:
        random.shuffle(working)

    displayed = []
    correct_letter = None

    for idx, (_, text) in enumerate(working):
        letter = LETTERS[idx]
        displayed.append(f"{letter}. {text}")
        if text == correct_text:
            correct_letter = letter

    if correct_letter is None:
        raise ValueError("Correct answer could not be determined after shuffling options.")

    return displayed, correct_letter

def _prompt_for_choice(option_count: int) -> str:
    valid_letters = {letter for letter in LETTERS[:option_count]}

    while True:
        user_input = input("Your answer: ").strip().upper()
        if user_input in valid_letters:
            return user_input
        print("Please enter a valid option letter (" + ", ".join(sorted(valid_letters)) + ").")

def main() -> None:
    question_file = QUESTION_FILE
    if len(sys.argv) > 1:
        question_file = Path(sys.argv[1]).expanduser()

    questions = load_questions(question_file)
    try:
        present_quiz(questions, shuffle_options=True)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
