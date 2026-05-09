score=0
prize_money=[1000,2000,5000,10000,20000,40000]
questions=[
    {
        "question":"What is my name?",
        "options":["A. Suvasis Das","B. Suraj Sharma","C. Abhishek Sharma","D. Virat Kohli"],
        "ans":"A"
    },
    {
        "question":"What is my fav sports?",
        "options":["A. Basketball","B. Football","C. Hockey","D. Cricket"],
        "ans":"D"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. func", "B. function", "C. define", "D. def"],
        "ans": "D"
    }
]
print("="*50)
print("Kaun Banega Corerpati")
print("="*50)
for i,q in enumerate(questions):
    print(f"\n💰 Prize for this question:{prize_money[i]:}\n")
    print(f"\nQ {i+1} . {q['question']}\n")
    for option in q["options"]:
        print(f"{option}")
    ans=input("\n Enter your ans(A/B/C/D) \n").upper()
    if(ans==q["ans"]):
        print(f"✅ Correct! You win ₹{prize_money[i]:,}")
        score+=1
    else:
        print(f"❌ Wrong! Correct answer was  {q['ans']}")
        print(f"💸 You go home with ₹ {prize_money[i-1] if i > 0 else 0 } ")
        break
else:
    print(f"\n🏆 You answered all questions correctly!")
    print(f"🎉 Total Prize: ₹{prize_money[score-1]}")


    
