import datetime
import random

month = int(input("Enter the actual month: "))
day = int(input("Enter the actual day: "))

current_year = datetime.date.today().year
new_year = datetime.date(current_year + 1, 1, 1)
today = datetime.date(current_year, month, day)

days_left = (new_year - today).days
print(f"There are {days_left} days left until the New Year!")

if days_left < 7:
    print("It's almost here! Time to set some goals.")
elif days_left < 30:
    print("Less than a month until the New Year! Time to set some goals!")
else:
    print("Plenty of time left. Reflect and plan for the year ahead!")
print("Let's do it together!")


def last_year_reflection():
    reflection = ""
    while True:
        print("\nChoose your preferred item from the following list:")
        print("1. Set a last year reflection")
        print("2. Update your last year reflection")
        print("3. Display your last year reflection")
        print("4. Return to the main menu")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            reflection = input("\n****************Year Reflection****************\nHow was your year? Share your thoughts: ")
        elif choice == '2':
            if reflection:
                print("\nEnter 1 to delete your reflection – 2 to change its content")
                update_choice = input("Enter your choice (1-2): ")
                if update_choice == '1':
                    reflection = ""
                    print("Your reflection has been deleted.")
                elif update_choice == '2':
                    reflection = input("\nHow was your year? Share your thoughts: ")
                else:
                    print("Invalid choice. Please choose 1 or 2.")
            else:
                print("\nYou haven't set a reflection yet!")
        elif choice == '3':
            if reflection:
                print(f"\nYour Last Year Reflection: {reflection}")
            else:
                print("\nYou haven't set a reflection yet!")
        elif choice == '4':
            return
        else:
            print("Invalid input! Please choose a number between 1 and 4.")



def new_year_resolutions():
    res1 = ""
    res2 = ""
    res3 = ""
    res4 = ""
    res5 = ""

    while True:
        print("\nChoose your preferred item from the following list:")
        print("1. Set a Year Resolution")
        print("2. Update a New Year resolution")
        print("3. Delete Resolution(s)")
        print("4. Display Resolution(s)")
        print("5. Return to the main menu")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            res_num = int(input("Enter which resolution you want to set (1-5): "))
            if res_num == 1:
                res1 = input("Set your first resolution: ")
            elif res_num == 2:
                res2 = input("Set your second resolution: ")
            elif res_num == 3:
                res3 = input("Set your third resolution: ")
            elif res_num == 4:
                res4 = input("Set your fourth resolution: ")
            elif res_num == 5:
                res5 = input("Set your fifth resolution: ")
            else:
                print("Invalid resolution number. Choose between 1 and 5.")
        elif choice == '2':
            res_num = int(input("Enter which resolution you want to update (1-5): "))
            if res_num == 1:
                if res1:
                    res1 = input("Set your first resolution: ")
                else:
                    print("Resolution 1 is empty. Set it first!")
            elif res_num == 2:
                if res2:
                    res2 = input("Set your second resolution: ")
                else:
                    print("Resolution 2 is empty. Set it first!")
            elif res_num == 3:
                if res3:
                    res3 = input("Set your third resolution: ")
                else:
                    print("Resolution 3 is empty. Set it first!")
            elif res_num == 4:
                if res4:
                    res4 = input("Set your fourth resolution: ")
                else:
                    print("Resolution 4 is empty. Set it first!")
            elif res_num == 5:
                if res5:
                    res5 = input("Set your fifth resolution: ")
                else:
                    print("Resolution 5 is empty. Set it first!")
            else:
                print("Invalid resolution number. Choose between 1 and 5.")
        elif choice == '3':
            delete_choice = input("Enter 1 if you want to delete all the resolutions and 2 for a specific one: ")
            if delete_choice == '1':
                res1 = res2 = res3 = res4 = res5 = ""
                print("All resolutions have been deleted.")
            elif delete_choice == '2':
                res_num = int(input("Enter the number of the resolution you want to delete (1-5): "))
                if res_num == 1:
                    res1 = ""
                    print("Resolution 1 has been deleted.")
                elif res_num == 2:
                    res2 = ""
                    print("Resolution 2 has been deleted.")
                elif res_num == 3:
                    res3 = ""
                    print("Resolution 3 has been deleted.")
                elif res_num == 4:
                    res4 = ""
                    print("Resolution 4 has been deleted.")
                elif res_num == 5:
                    res5 = ""
                    print("Resolution 5 has been deleted.")
                else:
                    print("Invalid resolution number. Choose between 1 and 5.")
            else:
                print("Invalid choice. Please enter 1 or 2.")
        elif choice == '4':
            display_choice = input("Enter 1 if you want to display all the resolutions and 2 for a specific one: ")
            if display_choice == '1':
                print(f"R1: {res1}")
                print(f"R2: {res2}")
                print(f"R3: {res3}")
                print(f"R4: {res4}")
                print(f"R5: {res5}")
            elif display_choice == '2':
                res_num = int(input("Enter the number of the resolution you want to display (1-5): "))
                if res_num == 1:
                    print(f"R1: {res1}")
                elif res_num == 2:
                    print(f"R2: {res2}")
                elif res_num == 3:
                    print(f"R3: {res3}")
                elif res_num == 4:
                    print(f"R4: {res4}")
                elif res_num == 5:
                    print(f"R5: {res5}")
                else:
                    print("Invalid resolution number. Choose between 1 and 5.")
            else:
                print("Invalid choice. Please enter 1 or 2.")
        elif choice == '5':
            return
        else:
            print("Invalid input! Please choose a number between 1 and 5.")


def new_year_challenge():
    challenge1 = "Write down three things you’re grateful for."
    challenge2 = "Spend 5 minutes reflecting on the past year."
    challenge3 = "Think about one new skill you want to learn."
    challenge4 = "Share a New Year’s wish with a friend."
    challenge5 = "Write a letter to yourself for next year."

    while True:
        print("\n********** New Year Challenge Time! **********")
        input_text = input("Press Enter to get a random challenge (or type 'exit' to stop): ")
        if input_text.lower() == 'exit':
            print("Exiting the challenge.")
            return
        else:
            challenge_number = random.randint(1, 5)

            if challenge_number == 1:
                print(f"Challenge: {challenge1}")
            elif challenge_number == 2:
                print(f"Challenge: {challenge2}")
            elif challenge_number == 3:
                print(f"Challenge: {challenge3}")
            elif challenge_number == 4:
                print(f"Challenge: {challenge4}")
            elif challenge_number == 5:
                print(f"Challenge: {challenge5}")


def main():
    while True:
        print("\nWelcome to New Year Navigator:")
        print("1. Last Year Reflection")
        print("2. New Year Resolutions")
        print("3. New Year’s challenge")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            last_year_reflection()
        elif choice == '2':
            new_year_resolutions()
        elif choice == '3':
            new_year_challenge()
        elif choice == '4':
            print("Exiting the New Year Navigator.")
            break
        else:
            print("Invalid input! Please choose a number between 1 and 4.")


main()
