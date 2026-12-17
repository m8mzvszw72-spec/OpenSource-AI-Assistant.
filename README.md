# OpenSource AI Assistant

An **early-stage, open-source Python learning project** with a working terminal chatbot, extractive text summariser, flashcard generator, and quiz generator. No accounts, API keys, or external packages are required.

> **Honest status:** The current features are rule-based / text-processing algorithms, **not a large language model**. Integrating an open-source AI model is a future goal.

## Features
- `chat`: rule-based chatbot
- `summarise`: ranks sentences by word frequency and selects key sentences
- `flashcards`: makes study cards from `Term: definition` lines
- `quiz`: asks questions built from those term/definition pairs
- Unit tests and a GitHub Actions workflow

## Requirements
Python 3.10 or newer.

## Quick start on Mac
1. Open Terminal and navigate to the unzipped project directory.
2. Run `python3 app.py`.
3. Choose a menu option. Press `0` to exit.

Run automated tests:

```bash
python3 -m unittest discover -s tests -v
```

## How to use
For flashcards and quizzes, enter lines like:

```text
CPU: Central processing unit
RAM: Random access memory
```

Submit a blank line to finish entering notes. For text summaries, paste text in one line or enter several lines, then submit an empty line.

## Project structure
- `app.py`: interactive command-line menu
- `assistant/chatbot.py`: rule-based chat
- `assistant/summariser.py`: extractive summarisation
- `assistant/study.py`: flashcards and quizzes
- `tests/`: unit tests
- `ROADMAP.md`: planned improvements
- `CONTRIBUTING.md`: contributing instructions

## Limitations
- Summaries are selected from the provided text, not AI-written.
- The chatbot only responds to a small set of keywords.
- Quiz answers require exact terms (case-insensitive).
- Do not paste confidential information into public issues or bug reports.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions and constructive feedback are welcome.

## Licence
MIT. See [LICENSE](LICENSE).
