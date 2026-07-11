import json 
import random
import string
from pathlib import Path


class Bank:
  database = 'database.json' # main database
  data = [] # copy data

  #loaded database in data with try-except handling
  try : 
    if Path(database).exists():
      with open(database, "r") as file:
        data = json.loads(file.read())
    else:
      print("no such file exist")   
  except Exception as err:
    print(f"an exception occured as {err}")

  # account creation function
  def create_account(self):
    print("\n" + "=" * 40)
    print("      CREATE NEW BANK ACCOUNT        ")
    print("=" * 40)

    info = {
      "name": input("Enter Your Name :- "),
      "age": int(input("Enter Your Age :- ")),
      "email": input("Enter Your Email :- "),
      "pin": input("Enter Your 4-digit Pin :- "),
      "accountNo.": Bank.__account_generate(), 
      "balance": 0
    }

    if info['age'] < 18:
      print("You must be 18 or older to create an account.")
    elif "@" not in info["email"] or "." not in info["email"].split("@")[-1]:
      print("Invalid Email: Please enter a valid email address.")
    elif len(info["pin"]) != 4 or not info["pin"].isdigit():
      print("Your PIN must be exactly 4 digits and numbers only.")
    else:
      print(" 🎉 Account has been created successfully!")
      print("-" * 40)      
      for i in info:
        print(f" • {i.capitalize()} : {info[i]}")
      print("-" * 40)
      print(" ⚠️  Please note down your account number!")
      print("=" * 40 + "\n")

      Bank.data.append(info) # info appended on data variables
      Bank.__update() 

  #create private class method for generating account num
  @classmethod
  def __account_generate(cls):
    alpha = random.choices(string.ascii_letters, k = 3)
    num = random.choices(string.digits, k = 3)
    spchar = random.choices("!@#$%^&*", k = 1)
    id = alpha + num + spchar
    random.shuffle(id)
    return "".join(id)


  #creating update function in private class method 
  @classmethod
  def __update(cls):
    with open(cls.database, 'w') as file:
      file.write(json.dumps(cls.data))

  ## Creating deposit_money function
  def deposit_money(self):
    print("\n" + "=" * 40)
    print("          DEPOSIT FUNDS              ")
    print("=" * 40)
    accnumber = input("Please tell your account number : ")
    pin = input("Please tell your current pin : ")
    #list comprehension
    userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

    if not userdata:
      print("Account number or PIN is incorrect or not found.")
    else:
      amount = int(input("Enter Amount to Deposit : "))
      print("-" * 40)
      if amount > 50000 or amount < 1000:
        print("Sorry! Deposit limits: 1,000 to 50,000.")
      else:
        userdata[0]['balance'] += amount
        Bank.__update()
        print(f"Successfully deposited {amount} Tk.")
        print(f"Current Balance: {userdata[0]['balance']} Tk.")
      print("=" * 40 + "\n")

  ## creating withdraw_money function
  def withdraw_money(self):
    print("\n" + "=" * 40)
    print("          WITHDRAW FUNDS             ")
    print("=" * 40)
    accnumber = input("Please tell your account number : ")
    pin = input("Please tell your current pin : ")

    userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

    if not userdata:
      print("Account number or PIN is incorrect or not found.")
    else:
      amount = int(input("Enter Amount to Withdraw : "))
      if userdata[0]['balance'] >= amount:
        userdata[0]['balance'] -= amount
        Bank.__update()
        print(f"Successfully withdrew {amount} Tk.")
        print(f"Remaining Balance: {userdata[0]['balance']} Tk.")
      else:
        print("Insufficient balance!")


  ## show_details function
  def show_details(self):
    print("\n" + "=" * 40)
    print("        VIEW ACCOUNT DETAILS         ")
    print("=" * 40)
    accnumber = input("Please tell your account number : ")
    pin = input("Please tell your current pin : ")
    # list comprehension
    userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

    if not userdata:
      print("Account number or PIN is incorrect or not found.")
    else:
      for i in userdata[0]:
        print(f"{i} : {userdata[0][i]}")


  ## update_details function
  def update_details(self):
    print("\n" + "=" * 40)
    print("        UPDATE PROFILE INFO          ")
    print("=" * 40)
    accnumber = input("please tell your account number : ")
    pin = input("Please tell your current pin : ")
    # list comprehension
    userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

    if not userdata:
      print("Account number or PIN is incorrect or not found.")
    else:
      print("\n--- Account Update Profile ---")
      print("Fill in the fields you want to change, or press [ENTER] to keep current details.")
      print("-" * 35)

      new_name = input("Enter new name (or press Enter to skip): ").strip()
      new_email = input("Enter new Email (or press Enter to skip): ").strip()
      new_pin = input("Enter new PIN (or press Enter to skip): ").strip()

      if new_name != "":
        userdata[0]["name"] = new_name
      if new_email != "":
        #validation check
        if "@" in new_email and "." in new_email.split("@")[-1]:
          userdata[0]["email"] = new_email
        else:
          print("Skipping Email update: Invalid format.")
      if new_pin != "":
        #validation check
        if len(new_pin) == 4 and new_pin.isdigit():
          userdata[0]["pin"] = new_pin
        else:
          print("Skipping PIN update: Must be 4 numbers.")

      # save update to database file
      Bank.__update()
      print("Profile details updated successfully!\n")
      print("=" * 40 + "\n")

  # account deletion function
  def delete_account(self):
    print("\n" + "=" * 40)
    print("         CLOSE / DELETE ACCOUNT       ")
    print("=" * 40)
    accnumber = input("please tell your account number : ")
    pin = input("Please tell your current pin : ")
    # list comprehension
    userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

    if not userdata:
      print("Account number or PIN is incorrect or not found.")
    else:
      confirm = input("Are you absolutely sure you want to delete your account? (yes/no): ").lower().strip()

      if confirm == "yes":
        Bank.data.remove(userdata[0]) # removes the account dictionary from the list
        Bank.__update()
        print("Your account has been deleted successfully.")
      else:
        print("Account deletion cancelled.")
      print("=" * 40 + "\n")



# Instance or Object for Bank Parent class or Superclass
user = Bank()


print("=" * 40)
print("     🏦 WELCOME TO CONSOLE BANKING     ")
print("=" * 40)
print(" [1] Create a New Account")
print(" [2] Deposit Funds")
print(" [3] Withdraw Funds")
print(" [4] View Account Details")
print(" [5] Update Profile Information")
print(" [6] Close / Delete Account")
print("-" * 40)

check = int(input("Enter your response :- "))

if check == 1:
  user.create_account()

elif check == 2:
  user.deposit_money()

elif check == 3:
  user.withdraw_money()

elif check == 4:
  user.show_details()

elif check == 5:
  user.update_details()

elif check == 6:
  user.delete_account()

else:
  print("Invalid Choice Selection.")