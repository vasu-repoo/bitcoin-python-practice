def quiz_game():
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["A. London", "B. Berlin", "C. Paris", "D. Madrid"],
            "answer": "C"
        },
        {
            "question": "Which language is this program written in?",
            "options": ["A. Java", "B. C++", "C. Python", "D. JavaScript"],
            "answer": "C"
        },
        {
            "question": "What does CPU stand for?",
            "options": ["A. Central Process Unit", "B. Central Processing Unit", "C. Computer Personal Unit", "D. Central Processor Utility"],
            "answer": "B"
        }
    ]

    score = 0
    print("=== Quiz Game ===\n")

    for q in questions:
        print(q["question"])
        for option in q["options"]:
            print(option)

        answer = input("Your answer (A/B/C/D): ").upper()

        if answer == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer is {q['answer']}\n")

    print(f"Your final score: {score}/{len(questions)}")

quiz_game()