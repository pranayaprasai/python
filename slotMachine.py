import random

MAX_LINES=3
MIN_BETS=1
MAX_BETS=100

ROWS=3
COLS=3

symbol_count={
    'A':2,
    'B':4,
    'C':6,
    'D':8,
}
symbol_value={
    'A':5,
    'B':4,
    'C':3,
    'D':2,
}

def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            if column[line] != symbol:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)
    return winnings, winning_lines

def slot_machine(rows,cols,symbols):
    all_symbols=[]
    for symbol,symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)
    
    columns=[]
    for _ in range(cols):
        column=[]
        current_symbols=all_symbols[:]
        for _ in range(rows):
            value=random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)

    return columns  

def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i,column in enumerate(columns):
            if i != len(columns) -1:
                print(column[row],end='|')
            else:
                print(column[row],end='')

        print()
                


def deposit():
    while True:
        amount=input('What is the amount deposited?:')
        if amount.isdigit():
            amount=int(amount)
            if amount>0:
                break
            else:
                print('amount should be greater then 0')
        else:
            print('please enter a positive number')
    return amount


def get_number_of_lines():
    while True:
        lines=input(f'What is number of lines you want to bet on? 1-{MAX_LINES}: ')
        if lines.isdigit():
            lines=int(lines)
            if 0<lines<=MAX_LINES:
                break
            else:
                print('lines should be greater then 0 less than 4')
        else:
            print('please enter a positive number')
    return lines
   
def get_bet():
    while True:
        amount=input('how much you want to bet on the line:')
        if amount.isdigit():
            amount=int(amount)
            if MAX_BETS>=amount>=MIN_BETS:
                break
            else:
                print('amount should be betn 0 and 100')
        else:
            print('please enter a positive number')
    return amount

def spin(balance):
    lines=get_number_of_lines()
    while True:
        bet=get_bet()
        total_bet=bet*lines

        if total_bet>balance:
            print(f'you do not have enough money.Your current balance:{balance}')
        else:
            break
    print(f'you are betting ${bet} in {lines} line.Total bet equal to {total_bet}')

    slots=slot_machine(ROWS,COLS,symbol_count)
    print_slot_machine(slots)
    winnings,winning_lines=check_winnings(slots,lines,bet,symbol_value)
    print(f'you won{winnings}')
    print(f'you won on line', *winning_lines)
    return winnings-total_bet


def main():
    balance=deposit()
    while True:
        print(f'current balance is :{balance}')
        ans=input('press enter to spin(q to quit)')
        if ans=='q':
            break
        balance +=spin(balance)
    print(f'you are left with{balance}')
    

main()



