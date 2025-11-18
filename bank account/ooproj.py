from bankaccount import *
Dave=bankAccount(1000,"Dave")
Maria=bankAccount(2000,"Maria")

Dave.getbalance()
Maria.getbalance()

Maria.deposit(500)
Maria.withdraw(500)
Dave.withdraw(1500)

Dave.transferAmount(500,Maria)
Dave.transferAmount(5000,Maria)

jim=intrestAccount(1000,'jim')
jim.deposit(100)
jim.getbalance()

tim=savingsAccount(1000,'Tim')
tim.getbalance()
tim.withdraw(100)
