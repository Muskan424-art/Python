from Password_analyzer import PasswordAnalyzer
from Phishing_checker import PhishingChecker
from Security_checklist import SecurityChecklist
from Cyber_quiz import CyberQuiz
from Incident_manager import main as incident_manager_main
def main():
    title = "CYBERSHIELD"
    subtitle = "PERSONAL DIGITAL SAFETY ASSISTANT"

    while True:
        print(title.center(50))
        print(subtitle.center(50))
        print("1. Password Strength Analyzer\n2. Phishing Awareness Checker\n3. Digital Security Checklist\n4. Cybersecurity Quiz\n5. Security Incident Manager\n6. Exit")
        try:
            choice = int(input("Enter your choice by the index: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        if(choice==1):
            PasswordAnalyzer().analyze_password()
        elif(choice==2):
            PhishingChecker().check_message()
        elif(choice==3):
            SecurityChecklist().run_checklist()
        elif(choice==4):
            CyberQuiz().start_quiz()
        elif(choice==5):
            incident_manager_main()
        elif(choice==6):
            print("Exiting.")
            break
        else:
            print("Invalid choice! Please select a number between 1 and 7.")


if __name__ == "__main__":
    main()