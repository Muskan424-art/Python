class IncidentManager:
    def __init__(self):
        self.incidents=[]
        self.valid_statuses=["Pending", "Reviewing", "Resolved"]
    
    def add_incident(self):
        print("\n    ADD NEW INCIDENT    \n")
        title=input("Enter incident title: ").strip()
        if not title:
            print("Error: Title cannot be empty.")
            return
        category=input("Enter incident category: ").strip()
        if not category:
            print("Error: Category cannot be empty.")
            return
        description=input("Enter incident description: ").strip()
        if not description:
            print("Error: Description cannot be empty.")
            return

        incident_id=len(self.incidents)+1
        incident={
            "id":incident_id,
            "title":title,
            "category":category,
            "description":description,
            "status":"Pending"
        }
        self.incidents.append(incident)
        print("\nIncident successfully recorded!")
        print("Incident ID:", incident_id)

    def view_incidents(self):
        print("\n    ALL INCIDENTS    \n")
        if not self.incidents:
            print("No incidents recorded yet.")
            return
        for incident in self.incidents:
            print("\nIncident ID:",incident["id"])
            print("Title:",incident["title"])
            print("Category:",incident["category"])
            print("Description:",incident["description"])
            print("Status:",incident["status"])
            print("\n")

    def update_status(self):
        print("\n    UPDATE INCIDENT STATUS    \n")
        if not self.incidents:
            print("No incidents available to update.")
            return
        try:
            incident_id=int(input("Enter Incident ID: "))
        except ValueError:
            print("Invalid ID! Please enter a number.")
            return
        for incident in self.incidents:
            if(incident["id"]==incident_id):
                print("\nCurrent Status:",incident["status"])
                print("\nAvailable Statuses:")
                for index, status in enumerate(self.valid_statuses,1):
                    print(index, status)
                try:
                    choice=int(input("Select new status (1-3): "))
                except ValueError:
                    print("Invalid input!")
                    return
                if(1<=choice<=len(self.valid_statuses)):
                    incident["status"]=self.valid_statuses[choice-1]
                    print("Incident status updated successfully!")
                else:
                    print("Invalid status selection.")
                return
        print("Incident ID not found.")

    def incident_summary(self):
        print("\n    INCIDENT SUMMARY    \n")
        total=len(self.incidents)
        pending=0
        reviewing=0
        resolved=0
        for incident in self.incidents:
            if(incident["status"]=="Pending"):
                pending+=1
            elif(incident["status"]=="Reviewing"):
                reviewing+=1
            elif(incident["status"]=="Resolved"):
                resolved+=1
        print("Total Incidents:",total)
        print("Pending:",pending)
        print("Reviewing:",reviewing)
        print("Resolved:",resolved)

def main():
    manager=IncidentManager()
    while True:
        print("\n CYBERSHIELD - INCIDENT MANAGER\n")
        print("1. Add New Incident")
        print("2. View All Incidents")
        print("3. Update Incident Status")
        print("4. Incident Summary")
        print("5. Return to Main Menu")
        choice = input("\nEnter your choice: ").strip()
        if(choice=="1"):
            manager.add_incident()
        elif(choice=="2"):
            manager.view_incidents()
        elif(choice=="3"):
            manager.update_status()
        elif(choice=="4"):
            manager.incident_summary()
        elif(choice=="5"):
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice! Please select 1-5.")
            
if __name__ == "__main__":
    main()