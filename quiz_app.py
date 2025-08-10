quiz_questions = [
    {
        "question" : "what ia the capital of Pakistan?",
        "options": ["Lahore","Islamabad","Multan","Karachi"],
        "answer": "Islamabad"
    },
    {
        "question": "who is the founder of MicroSoft?",
        "options": ["Steve Jobs", "Bill Gates", "Elon Musk", "Mark Zuckerberg"],
        "answer": "Bill Gates"
    },
    {
        "question": "which language is used in Web Developoment?",
        "options": ["Python","Java","C++","HTML"],
        "answer": "HTML"
    }
]
def run_quiz(questions):
    score = 0

    for idx, q in enumerate(questions):
        print(f"\nQuestion  {idx + 1}: {q["question"]}")
        for i, option in enumerate(q['options'], 1):
            print(f"{i}. {option}")

        while True:
            try:
                choice = int(input("Enter Your choice(1-4): "))
                if 1 <= choice <= len(q['options']):
                    break
                else:
                    print("Enter A Valid Option(1-4)")
            except ValueError:
                print("Only Numbers Allowed..")

        if q ["options"][choice - 1].lower() == q['answer'].lower():
            print("CORRECT!")
            score += 1
        
        else:
            print(f"Wrong!\nCorrect answer: {q['answer']}")
        
    print(f"\n Your Final Score: {score} out of {len(questions)}")
    if score == len(questions):
        print("⭐ Excellent! You got all answers right.")
    elif score >= len(questions) // 2:
        print("👍 good Job! keep practicing..")
    else:
        print("📘 Keep learning! You can do better next time.")

if __name__ == "__main__":
    print("WELCOME TO THE PYTHON QUIZZ..")
    run_quiz(quiz_questions)