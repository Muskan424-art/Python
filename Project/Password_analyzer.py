class PasswordAnalyzer:
    def __init__(self):
        self.valid = True
        try:
            self.a = int(input("Enter the length of password: "))
            print("Enter 1 if password contains uppercase letter or 0 if it doesn't.")
            self.u = int(input("Enter 1 or 0: "))
            print("Enter 1 if password contains lowercase letter or 0 if it doesn't.")
            self.l = int(input("Enter 1 or 0: "))
            print("Enter 1 if password contains number or 0 if it doesn't.")
            self.n = int(input("Enter 1 or 0: "))
            print("Enter 1 if password contains special character or 0 if it doesn't.")
            self.c = int(input("Enter 1 or 0: "))
        except ValueError:
            print("Invalid input! Please enter numbers only.")
            self.valid = False

    def analyze_password(self):
        if not self.valid:
            print("Cannot analyze due to invalid input.")
            return
        if self.a <= 0 or self.u not in [0, 1] or self.l not in [0, 1] or self.n not in [0, 1] or self.c not in [0, 1]:
            print("Invalid information.")
            return
        all=self.u==1 and self.l==1 and self.n==1 and self.c==1
        if(self.a<8):
            print("The password is weak.")
        elif(self.a>=12 and all):
            print("The password is very strong.")
        elif(self.a>= 8 and all):
            print("The password is strong.")
        else:
            print("The password is moderate.")

if __name__ == "__main__":
    p1 = PasswordAnalyzer()
    p1.analyze_password()