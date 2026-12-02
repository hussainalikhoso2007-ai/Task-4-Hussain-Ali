# DECODELABS - PROJECT 4
# GENERAL KNOWLEDGE QUIZ

score = 0

print("===== GENERAL KNOWLEDGE QUIZ =====")
print("Answer the following 3 questions.\n")

# Question 1
answer = input("1. What is the capital of France? ")

if answer.strip().lower() == "paris":
    print("Correct answer!")
    score += 1
else:
    print("Incorrect! The correct answer is Paris.")

# Question 2
answer = input("\n2. Which planet is known as the Red Planet? ")

if answer.strip().lower() == "mars":
    print("Correct answer!")
    score += 1
else:
    print("Incorrect! The correct answer is Mars.")

# Question 3
answer = input("\n3. How many days are there in a week? ")

if answer.strip().lower() == "7":
    print("Correct answer!")
    score += 1
else:
    print("Incorrect! The correct answer is 7.")

# Final Score
print("\n===== QUIZ RESULT =====")
print("Your Final Score:", score, "/ 3")

if score == 3:
    print("Excellent! All answers are correct!")
elif score >= 1:
    print("Good effort! Keep learning.")
else:
    print("Keep practicing. You can do better!")