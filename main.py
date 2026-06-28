
from account import Account
from bank import Bank
from atm_display import ATMDisplay

# your code here

display = ATMDisplay()
bank = Bank()
display.welcome()
attempt = 3
while attempt > 0:
      acount_number = input("Please enter your acount_number: ")

      details = bank.find_account(acount_number)
      if details is None:
          print("Account not found.")
          attempt -= 1
          print(f"{attempt} attempts left")
          continue
      else:
          user_pin = input("Please enter your pin: ")
          if user_pin == details.pin:
              exit = False
              account_details = bank.authenticate(acount_number, user_pin)
              while exit == False:

                  display.show_menu()
                  menu_choice = input("Enter choice: ")
                  if menu_choice == "1":
                     print( account_details.balance)
                  elif menu_choice == "2":
                      desposit_amount = int(input("how much do you want to deposit?"))
                      account_details.deposit(desposit_amount)

                  elif menu_choice == "5":
                      exit = True
                      attempt = 0
                  elif menu_choice == "3":
                      withdraw_amount = int(input("how much do you want to withdraw?"))
                      success = account_details.withdraw(withdraw_amount)
                      if not success:
                          display.show_message("Insufficient funds. Transaction cancelled.")
                  elif menu_choice == "4":
                      display.show_history(account_details.transaction_history)

          else:
            print(f"please enter a valid pin, {attempt} attempt left")
            attempt -= 1


