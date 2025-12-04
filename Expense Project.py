import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class ExpenseSharing:
    def __init__(self, friends):
        self.friends = friends
        self.expenses = {friend: 0 for friend in friends}
        self.balances = {friend: 0 for friend in friends}
        
        self.expense_log = []

    def add_expense(self, payer, amount, participants):
        split_amount = np.round(amount / len(participants), 2)

        for participant in participants:
            if participant != payer:
                self.expenses[participant] += split_amount
                self.expenses[payer] -= split_amount

        self.balances[payer] += amount
        for participant in participants:
            self.balances[participant] -= split_amount
        
        self.expense_log.append({
            "Payer": payer,
            "Amount": amount,
            "Participants": ",".join(participants),
            "Split Amount": split_amount
        })


    def Process_Expense(self):
        
        print("\n           EXPENSE SUMMARY \n")
        
        for frnd_1, bal_1 in self.expenses.items():
            if bal_1 > 0:
                print(f"{frnd_1} needs to be reimbursed Rs.{bal_1:.2f}")
            elif bal_1 < 0:
                print(f"{frnd_1} owes Rs.{-bal_1:.2f}")
            else:
                print(f"{frnd_1} is settled up")


        print("\n           FINAL SETTLEMENT \n")
        creditors = []
        debtors = []

        for frnd_2, bal_2 in self.balances.items():
            if bal_2 > 0:
                creditors.append([frnd_2, bal_2])
            elif bal_2 < 0:
                debtors.append([frnd_2, bal_2])

        while debtors and creditors:
            debtor, debt_amount = debtors.pop()
            creditor, credit_amount = creditors.pop()
            payment = min(abs(debt_amount), credit_amount)

            print(f"{debtor} owes {creditor}: Rs.{payment}")

            if abs(debt_amount) > payment:
                debtors.append([debtor, debt_amount + payment])
            if credit_amount > payment:
                creditors.append([creditor, credit_amount - payment])

    def export_logs(self):
        df = pd.DataFrame(self.expense_log)
        print("\n           EXPENSE LOG IN DATAFRAME \n")
        print(df)
        return df

    def plot_expenses(self):

        names = list(self.balances.keys())
        values = [abs(v) for v in self.balances.values()]

        plt.figure(figsize=(6, 4))
        plt.bar(names, values)
        plt.title("Total Net Expense Distribution Among Friends")
        plt.xlabel("Friends")
        plt.ylabel("Amount (Rs.)")
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    
    frnds = input("Enter all Participants(Friends) \n\nSeparate Names by ',': ").split(',')
    frnds = [f.strip() for f in frnds]

    X = ExpenseSharing(frnds)
    print("\nIf the Expense Sharing is finished, Enter '=' ....\n ")

    while True:
        payer = input("Name of the payer : ").strip()
        if payer == "=":
            break
        amount = float(input("Amount paid: "))
        participants = input("Participants: ").split(',')
        participants = [p.strip() for p in participants]

        X.add_expense(payer, amount, participants)

    print("\nProcessing Expenses ......\n")
    X.Process_Expense() 


    df = X.export_logs()
    
    X.plot_expenses()
