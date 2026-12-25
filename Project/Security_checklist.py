
class SecurityChecklist:
    def __init__(self):
        self.questions=[
            "Do you use strong, unique passwords?",
            "Is two-factor authentication enabled?",
            "Do you regularly update your software?",
            "Do you avoid clicking unknown links?",
            "Do you use a screen lock on your device?",
            "Do you review account login activity?",
            "Do you avoid sharing OTPs and passwords?"
        ]
        self.results={}
    def run_checklist(self):
        print("\n CYBERSHIELD - SECURITY CHECKLIST\n")
        for i, question in enumerate(self.questions, start=1):
            while True:
                print(f"{i}.{question}")
                answer = input("Enter 1 for Yes or 0 for No: ")
                if answer=="1":
                    self.results[question]="Yes"
                    break
                elif answer=="0":
                    self.results[question] = "No"
                    break
                else:
                    print("Invalid input! Please enter 1 or 0.\n")

        total_questions=len(self.questions)
        completed=list(self.results.values()).count("Yes")
        needs_improvement=list(self.results.values()).count("No")
        score=(completed/total_questions)*100

        print("\n       CYBERSHIELD REPORT\n")
        print(f"Total Questions       : {total_questions}")
        print(f"Completed             : {completed}")
        print(f"Needs Improvement     : {needs_improvement}")
        print(f"Completion Score      : {score:.2f}%")

        if(score>=80):
            print("\nExcellent security practices!")
        elif(score>=50):
            print("\nGood progress!")
        else:
            print("\nYour security needs improvement.")

if __name__ == "__main__":
    checklist = SecurityChecklist()
    checklist.run_checklist()
