import random
score=0
questions = [
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Saturn"],
        "ans": "B"
    },
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Kolkata", "C. New Delhi", "D. Chennai"],
        "ans": "C"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. func", "B. function", "C. define", "D. def"],
        "ans": "D"
    },
    {
        "question": "How many players are there in a cricket team?",
        "options": ["A. 9", "B. 10", "C. 11", "D. 12"],
        "ans": "C"
    },
    {
        "question": "What is the full form of CPU?",
        "options": ["A. Central Process Unit", "B. Central Processing Unit", "C. Computer Personal Unit", "D. Core Processing Unit"],
        "ans": "B"
    },
    {
        "question": "Who invented the telephone?",
        "options": ["A. Thomas Edison", "B. Nikola Tesla", "C. Alexander Graham Bell", "D. Albert Einstein"],
        "ans": "C"
    },
    {
        "question": "Which is the largest ocean in the world?",
        "options": ["A. Atlantic", "B. Indian", "C. Arctic", "D. Pacific"],
        "ans": "D"
    },
    {
        "question": "What does RAM stand for?",
        "options": ["A. Random Access Memory", "B. Read Access Mode", "C. Run Application Memory", "D. Random Application Mode"],
        "ans": "A"
    },
    {
        "question": "Which country hosted the 2024 Olympics?",
        "options": ["A. USA", "B. Japan", "C. France", "D. UK"],
        "ans": "C"
    },
    {
        "question": "What is 12 × 12?",
        "options": ["A. 124", "B. 144", "C. 134", "D. 154"],
        "ans": "B"
    }
]

lifelines={
    "audience":True
}


def audience_poll(correct_ans):
    all_opts=["A","B","C","D"]
    correct_votes=random.randint(45,75)
    leftover=100-correct_votes
    a=random.randint(0,leftover)
    b=random.randint(0,leftover-a)
    c=leftover-a-b
    wrong_votes=[a,b,c]
    poll={}
    j=0
    for opt in all_opts:
        if(opt==correct_ans):
            poll[opt]=correct_votes
        else:
            poll[opt]=wrong_votes[j]
            j+=1
    # Result print karo
    print("\n👥 Audience Poll Results:")
    for opt, pct in poll.items():
        bar = "█" * (pct // 5)          # har 5% pe ek block
        print(f"    {opt}: {bar} {pct}%")





prize_money = [1000, 2000, 5000, 10000, 20000, 40000, 80000, 160000, 320000, 1000000]
print("="*50)
print("Kaun Banega Corerpati")
print("="*50)



for i,q in enumerate(questions):
    print(f"\n💰 Prize for this question:{prize_money[i]:}\n")
    print(f"\nQ {i+1} . {q['question']}\n")
    for option in q["options"]:
        print(option)

    while True:
        print()
        if lifelines["audience"]:
            print("    L1 → Audience Poll")

        ans = input("Enter answer (A/B/C/D), L1 for lifeline, Q to Quit: ").upper()

        if ans == "Q":
            print(f"\n🚪 Aapne quit kiya!")
            print(f"💰 Aap ghar le jaate hain: ₹{prize_money[i-1] if i > 0 else 0:,}")
            exit()

        elif ans == "L1":
            if lifelines["audience"]:
                audience_poll(q["ans"])
                lifelines["audience"] = False
            else:
                print("❌ Lifeline already use ho chuki hai!")

        elif ans in ["A", "B", "C", "D"]:
            break

        else:
            print("⚠️ Invalid! A/B/C/D, L1 ya Q likho.")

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


    
