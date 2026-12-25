class CyberQuiz:
    def __init__(self):
        self.questions=[
            {
                "question":"What is the safest way to protect an online account?",
                "options":{
                    "A":"Use the same password everywhere.",
                    "B":"Use a unique password and enable 2FA.",
                    "C":"Share your password with friends.",
                    "D":"Use your birth date as a password."
                },
                "answer":"B"
            },
            {
                "question":"What is the main purpose of Two-Factor Authentication (2FA)?",
                "options":{
                    "A":"To make passwords shorter.",
                    "B":"To share account access.",
                    "C":"To add an extra layer of security.",
                    "D":"To remove account passwords."
                },
                "answer":"C"
            },
            {
                "question":"What is phishing?",
                "options":{
                    "A":"A method of stealing personal information through fake messages.",
                    "B":"A way to improve internet speed.",
                    "C":"A type of computer hardware.",
                    "D":"A method of backing up files."
                },
                "answer":"A"
            },
            {
                "question":"What is malware?",
                "options":{
                    "A":"A security update.",
                    "B":"A computer programming language.",
                    "C":"A type of computer monitor.",
                    "D":"Malicious software designed to harm systems."
                },
                "answer":"D"
            },
            {
                "question":"How can you protect your personal information online?",
                "options":{
                    "A":"Share your location publicly.",
                    "B":"Avoid sharing sensitive information on unknown websites.",
                    "C":"Post your passwords online.",
                    "D":"Accept every unknown friend request."
                },
                "answer":"B"
            }
        ]
        self.score=0
    def start_quiz(self):
        print("\n      CYBERSHIELD — CYBERSECURITY QUIZ\n")
        for i, q in enumerate(self.questions, start=1):
            print(f"\nQuestion {i} of 5")
            print("\n"+q["question"])

            for option, value in q["options"].items():
                print(f"{option}.{value}")

            while True:
                user_answer=input("\nEnter your answer (A / B / C / D): ").strip().upper()
                if user_answer in ["A","B","C","D"]:
                    break
                else:
                    print("Invalid input! Please enter A,B,C or D.")

            if user_answer==q["answer"]:
                print("Correct! Well done.")
                self.score+=1
            else:
                print("Incorrect!")
                print(f"Correct answer:{q['answer']}\n")

        print("\n          QUIZ COMPLETED!\n")
        print(f"Your final score:{self.score}/5")
        if(self.score==5):
            print("Excellent! You are a Cybersecurity Expert!")
        elif(self.score>=3):
            print("Good job! You have basic cybersecurity knowledge.")
        else:
            print("Keep learning! Improve your cybersecurity knowledge.")
        print("="*45)

if __name__ == "__main__":
    quiz = CyberQuiz()
    quiz.start_quiz()