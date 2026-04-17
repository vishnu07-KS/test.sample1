#5. Write a program to simulate withdrawing money until balance becomes zero using a while loop.
'''Input: Balance = 500, Withdraw = 100
Output: 5 withdrawals possible'''

balance=int(input("enter a balance: "))
withdraw=int(input("enter a withdraw: "))

count=0
while balance>=withdraw:
    balance=balance-withdraw
    count=count+1
print("withdraw possible:",count)
