class PhishingChecker:
    def __init__(self):
        self.warning_keywords = ["urgent", "verify", "password", "bank","click here", "free", "prize", "account suspended"]
    def check_message(self):
        message=input("Enter your message: ").lower()
        c=0
        detected_keywords=[]
        print("\nChecking message.")
        for word in self.warning_keywords:
            if word in message:
                c+=1
                detected_keywords.append(word)
        print("\nTotal warning indicators:",c)
        print("Detected keywords:",detected_keywords)
        if c==0:
            print("Risk Level: Low Risk")
        elif c<=2:
            print("Risk Level: Medium Risk")
        else:
            print("Risk Level: High Risk")

if __name__ == "__main__":
    checker = PhishingChecker()
    checker.check_message()