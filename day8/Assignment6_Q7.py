#Q7.Create a class BankAccount with:
#account number
#balance
#Add methods to deposit and withdraw money.


class BankAccount:
    def __init__(self,account_number:int,balance:int):
        self.account=account_number
        self.bal=balance
    def deposit_details(self,total_amount):
           print("The Account number: ",self.account)
           print("The Account Balance: ",self.bal)
           self.bal= self.bal+total_amount
           print("The Deposit ammount on account: ",total_amount)

    def withdraw_money(self,total_ammount):
         if total_ammount<=self.bal:
              self.bal=self.bal-total_ammount  
              print("The withdraw amount: ",total_ammount)
         else:
              print("Insufficient balance....")
    def display(self):
         
         print("The Account Balance: ",self.bal)
a1=BankAccount(101,50000)
a1.deposit_details(500)
a1.withdraw_money(548)
a1.display()
