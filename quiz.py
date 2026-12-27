import random


def load_questions(path):
    """Read 'question|answer' lines and return a list of dictionaries."""
    questions = []
    with open(path, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue  # skip blank lines
            parts = line.split("|")
            if len(parts) != 2 or not parts[0].strip() or not parts[1].strip():
                print(f"Warning: skipping badly formatted line {number}")
                continue
            questions.append({"question": parts[0].strip(),
                              "answer": parts[1].strip()})
    return questions


def ask_question(q):
    """Ask one question. Return True if the answer is correct."""
    reply = input(f"\n{q['question']} ").strip().lower()
    accepted = [a.strip().lower() for a in q["answer"].split(",")]
    if reply in accepted:
        print("Correct!")
        return True
    print("Wrong.")
    return False


def choose_count(total):
    """Keep asking until the user enters a number from 1 to total."""
    while True:
        choice = input(f"How many questions? (1-{total}) ").strip()
        if choice.isdecimal() and 1 <= int(choice) <= total:
            return int(choice)
        print("Please enter a valid number.")


def play(questions):
    """Play one round and show the results."""
    count = choose_count(len(questions))
    selected = questions.copy()
    random.shuffle(selected)
    selected = selected[:count]

    score = 0
    wrong = []
    for q in selected:
        if ask_question(q):
            score += 1
        else:
            wrong.append(q)

    print(f"\nScore: {score}/{count} ({score / count * 100:.0f}%)")
    if wrong:
        print("\nReview these:")
        for q in wrong:
            print(f"- {q['question']}  Answer: {q['answer']}")


def main():
    try:
        questions = load_questions("questions.txt")
    except FileNotFoundError:
        print("questions.txt not found. Put it in the folder you run this from.")
        return
    if not questions:
        print("No valid questions found.")
        return
    while True:
        play(questions)
        if input("\nPlay again? (y/n) ").strip().lower() != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
