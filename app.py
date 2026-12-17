"""Terminal entry point: python3 app.py"""
from assistant.chatbot import reply
from assistant.summariser import summarise
from assistant.study import parse_notes, format_cards, check_answer


def read_multiline() -> str:
    print("Paste your notes/text. Press Enter on an empty line to finish:")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if not line.strip():
            break
        lines.append(line)
    return "\n".join(lines)


def main() -> None:
    print("\nOpenSource AI Assistant (starter demo; not an LLM)")
    while True:
        print("\n1) Chat  2) Summarise  3) Flashcards  4) Quiz  0) Exit")
        try:
            choice = input("Choose: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            print("Reply:", reply(input("You: ")))
        elif choice == "2":
            text = read_multiline()
            print("Summary:", summarise(text) or "Nothing to summarise.")
        elif choice in ("3", "4"):
            cards = parse_notes(read_multiline())
            if choice == "3":
                print(format_cards(cards))
            elif not cards:
                print("No valid cards. Use 'Term: definition' on each line.")
            else:
                correct = 0
                for term, definition in cards:
                    answer = input(f"What term matches: {definition}? ")
                    if check_answer(term, answer):
                        correct += 1
                        print("Correct!")
                    else:
                        print(f"Not quite. Answer: {term}")
                print(f"Score: {correct}/{len(cards)}")
        else:
            print("Please choose 0, 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
