import json
import random
import string
from pathlib import Path


class Bank:

    database = Path(__file__).parent / "data.json"
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("No such file exists.")
    except Exception as e:
        print(f"An exception occurred: {e}")

    @staticmethod
    def __Update():
        with open(Bank.database, 'w') as f2:
            f2.write(json.dumps(Bank.data))

    @classmethod
    def __AccountNumGenerate(cls):
        num = random.choices(string.digits, k=16)
        random.shuffle(num)
        return "".join(num)

    def CreateAccount(self):
        info = {
            "name": input("Enter your name - "),
            "age": int(input("Enter your age - ")),
            "email": input("Enter your email - "),
            "accNo": Bank.__AccountNumGenerate(),
            "pin": input("Enter your 4 digit pin - "),
            "balance": 0
        }

        if info["age"] < 18:
            print("Sorry, you are underage.")
            return

        if len(info["pin"]) != 4:
            print("Invalid PIN length.")
            return

        print("Account created successfully.\n")

        for i in info:
            print(f"{i}: {info[i]}")

        print("\nPlease note down your account number.")

        Bank.data.append(info)
        Bank.__Update()

    def DepositMoney(self):
        Deposit_AccNumber = input("Please enter your account number: ")
        Deposit_Pin = input("Please enter your pin: ")

        userdata = [
            i for i in Bank.data
            if i["accNo"] == Deposit_AccNumber and i["pin"] == Deposit_Pin
        ]

        if not userdata:
            print("No matching account found.")
            return

        Amt = int(input("How much money do you want to deposit? "))

        if Amt <= 0:
            print("Invalid amount entered.")
            return

        userdata[0]["balance"] += Amt

        Bank.__Update()
        print("Money deposited successfully.")

    def WithdrawMoney(self):
        Withdraw_AccNumber = input("Please enter your account number: ")
        Withdraw_Pin = input("Please enter your pin: ")

        userdata = [
            i for i in Bank.data
            if i["accNo"] == Withdraw_AccNumber and i["pin"] == Withdraw_Pin
        ]

        if not userdata:
            print("No account found.")
            return

        Amt = int(input("Enter the amount you want to withdraw: "))

        if Amt <= 0:
            print("Invalid amount.")
            return

        if userdata[0]["balance"] < Amt:
            print("Insufficient funds.")
            return

        userdata[0]["balance"] -= Amt

        Bank.__Update()
        print("Money withdrawn successfully.")

    def ShowDetails(self):
        thisAccNo = input("Enter your account number: ")
        thisPin = input("Enter your pin: ")

        userdata = [
            i for i in Bank.data
            if i["accNo"] == thisAccNo and i["pin"] == thisPin
        ]

        if not userdata:
            print("No account found.")
            return

        print("\nYour Information:\n")

        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")

    def updateDetails(self):
        thisAccNo = input("Enter your account number: ")
        thisPin = input("Enter your pin: ")

        userdata = [
            i for i in Bank.data
            if i["accNo"] == thisAccNo and i["pin"] == thisPin
        ]

        if not userdata:
            print("No such user found.")
            return

        print("You cannot change Age, Account Number, or Balance.")
        print("Leave a field empty if you don't want to change it.\n")

        newdata = {
            "name": input("Enter new name or press Enter: "),
            "email": input("Enter new email or press Enter: "),
            "pin": input("Enter new pin or press Enter: ")
        }

        if newdata["name"] == "":
            newdata["name"] = userdata[0]["name"]

        if newdata["email"] == "":
            newdata["email"] = userdata[0]["email"]

        if newdata["pin"] == "":
            newdata["pin"] = userdata[0]["pin"]

        newdata["age"] = userdata[0]["age"]
        newdata["accNo"] = userdata[0]["accNo"]
        newdata["balance"] = userdata[0]["balance"]

        for i in newdata:
            userdata[0][i] = newdata[i]

        Bank.__Update()
        print("Details updated successfully.")

    def DeleteAccount(self):
        thisAccNo = input("Enter your account number: ")
        thisPin = input("Enter your pin: ")

        userdata = [
            i for i in Bank.data
            if i["accNo"] == thisAccNo and i["pin"] == thisPin
        ]

        if not userdata:
            print("No such account found.")
            return

        check = input("Press Y to confirm deletion: ")

        if check.lower() != "y":
            print("Deletion cancelled.")
            return

        Bank.data.remove(userdata[0])

        Bank.__Update()
        print("Account deleted successfully.")


user = Bank()

print("Press 1 for creating an account")
print("Press 2 for depositing money")
print("Press 3 for withdrawing money")
print("Press 4 for showing details")
print("Press 5 for updating details")
print("Press 6 for deleting account")

check = int(input("Tell your response: "))

if check == 1:
    user.CreateAccount()

elif check == 2:
    user.DepositMoney()

elif check == 3:
    user.WithdrawMoney()

elif check == 4:
    user.ShowDetails()

elif check == 5:
    user.updateDetails()

elif check == 6:
    user.DeleteAccount()

else:
    print("Invalid choice.")