# Gender Class
class Gender:
    def __init__(self, name, gender):
        self.name = name
        self.gender = gender

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Gender: {self.gender}")


# Chromosome Class
class Chromosome:
    def __init__(self, chromosome_type):
        self.chromosome_type = chromosome_type

    def show_info(self):
        print(f"Chromosome Type: {self.chromosome_type}")


# Lists to store objects
Gender_list = []
Chromosome_list = []


while True:
    print("\n===== MENU =====")
    print("1. Add Person")
    print("2. Display Information")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        gender = input("Enter gender (male/female): ").strip().lower()

        # Validate gender
        if gender not in ["male", "female"]:
            print("Invalid gender. Please enter male or female.")
            continue

        # Create Gender object
        new_gender = Gender(name, gender)

        # Assign chromosome based on gender
        if gender == "male":
            new_chromosome = Chromosome("XY")
        else:
            new_chromosome = Chromosome("XX")

        # Store objects
        Gender_list.append(new_gender)
        Chromosome_list.append(new_chromosome)

        print("Person added successfully!")

    elif choice == "2":

        if len(Gender_list) == 0:
            print("No records found.")

        else:
            print("\n----- STORED INFORMATION -----")

            for i in range(len(Gender_list)):
                Gender_list[i].show_info()
                Chromosome_list[i].show_info()
                print("-----------------------------")

    elif choice == "3":
        print("Program Ended.")
        break

    else:
        print("Invalid choice. Try again.")
          
        