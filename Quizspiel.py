Quiz_Bank = [
    {"question":"Which Programming language are you using right now?", "answer":"Python"},
    {"question":"What is the main purpose of IT?", "answer":"Problem Solving"},
    {"question":"What is 10*50?", "answer":"500"}
    ]

attemps = 2
answerd = 0
lose = False

for index, quiz in enumerate(Quiz_Bank):
    question = quiz["question"]
    answer = quiz["answer"].lower()
    count = 0

    user_input = input(question + " ").lower()

    while user_input != answer and not lose:
        if count < attemps:
            user_input = input(question).lower()
            count += 1
        else: 
            lose=True
            break
    
    if not lose:
        answerd += 1
        print(f"Yay, Right answer. questions remaining {len(Quiz_Bank)}/{index+1}")
    else:
        break

if lose:
    print(f"Exam fail, You Answerd {len(Quiz_Bank)}/{answerd} ❌")
    print("Question and answers:")
    for quiz in Quiz_Bank:
        question = quiz["question"]
        answer = quiz["answer"]
        print(f"{question} {answer}")
else:
    print("Exam passed successfully 🎉")