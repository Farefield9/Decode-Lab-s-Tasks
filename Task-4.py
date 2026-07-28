# GENERAL KNOWLEDGE QUIZ

questions = [
    {
        "question": "1. What is the capital of India?",
        "options": ["A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "2. Which planet is known as the Red Planet?",
        "options": ["A. Venus", "B. Earth", "C. Mars", "D. Jupiter"],
        "answer": "C"
    },
    {
        "question": "3. Who developed Python?",
        "options": ["A. Dennis Ritchie", "B. James Gosling", "C. Guido van Rossum", "D. Bjarne Stroustrup"],
        "answer": "C"
    },
    {
        "question": "4. Which is the largest ocean?",
        "options": ["A. Indian Ocean", "B. Pacific Ocean", "C. Atlantic Ocean", "D. Arctic Ocean"],
        "answer": "B"
    },
    {
        "question": "5. What is the national animal of India?",
        "options": ["A. Lion", "B. Tiger", "C. Elephant", "D. Leopard"],
        "answer": "B"
    }
]

score = 0

print("=" * 40)
print("      GENERAL KNOWLEDGE QUIZ")
print("=" * 40)

for q in questions:
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)

    answer = input("Enter your answer (A/B/C/D): ").strip().upper()

    if answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! Correct Answer: {q['answer']}")

print("\n" + "=" * 40)
print(f"Your Final Score: {score}/{len(questions)}")

percentage = (score / len(questions)) * 100
print(f"Percentage: {percentage:.2f}%")

if percentage >= 80:
    print("Excellent!")
elif percentage >= 60:
    print("Good Job!")
elif percentage >= 40:
    print("Keep Practicing!")
else:
    print("Better Luck Next Time!")
