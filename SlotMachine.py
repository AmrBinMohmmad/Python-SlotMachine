import random

MAX_BET = 100
MIN_BET = 1
MAX_LINES = 3

ROWS = 3
COLS = 3

symbols = {
    "A": 2,
    "B": 4,
    "C": 3,
    "D": 2,
    "E": 1
}

def check_winning_lines(coulmns, lines, bet):
    winnings = 0
    for line in range(lines):
        symbol = coulmns[0][line]
        for col in range(1, len(coulmns)):
            if coulmns[col][line] != symbol:
                break
        else:
            winnings += bet * symbols[symbol]
    return winnings



def get_slot_machine_spin(ROWS, COLS,symbols):
    all_symbols = []
    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)
    
    coulmns = []
    for col in range(COLS):
        column = []
        current_symbols = all_symbols[:]
        for row in range(ROWS):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        coulmns.append(column)
    return coulmns  

def print_slot_machine(coulmns):
    for row in range(ROWS):
        for col in range(len(coulmns)):
            print(coulmns[col][row], end=" | ")
        print()
     
def deposit():
    while True:
        amount = input("Enter the amount to deposit: $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                print(f"Deposited: ${amount}")
                return amount
            else:
                print("Deposit amount must be positive.")
        else:
            print("Invalid input. Please enter a valid amount.")

def get_lines():
    while True:
        lines = input(f"Enter the number of lines to bet on (1-{MAX_LINES}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                print(f"You have chosen to bet on {lines} lines.")
                return lines
            else:
                print(f"Please enter a number between 1 and {MAX_LINES}.")
        else:
            print("Invalid input. Please enter a valid number.")

def get_bet():
    while True:
        bet = input("Enter your bet amount: $")
        if bet.isdigit():
            bet = int(bet)
            if MIN_BET <= bet <= MAX_BET:
                print(f"You have placed a bet of: ${bet}")
                return bet
            else:
                print("Bet amount must be positive.")
        else:
            print("Invalid input. Please enter a valid amount.")

def game(balance):
    lines = get_lines()
    bet = get_bet()
    
    if bet * lines > balance:
        print("Insufficient balance for this bet.")
        return balance
    
    slots = get_slot_machine_spin(ROWS, COLS, symbols)
    print_slot_machine(slots)
    
    winnings = check_winning_lines(slots, lines, bet)
    balance += winnings - (bet * lines)
    
    if winnings > 0:
        print(f"You won ${winnings}!")
    else:
        print("You lost this round.")
    
    print(f"Your new balance is: ${balance}")
    return balance
def main():
    balance = deposit()
    while True:
        print(f"Current balance: ${balance}")
        if balance <= 0:
            print("You have run out of money! Game over.")
            break
        
        play = input("Do you want to play a round? (y/n): ").lower()
        if play == 'y':
            balance = game(balance)
        elif play == 'n':
            print("Thank you for playing! Your final balance is: $", balance)
            break
        else:
            print("Invalid input. Please enter 'y' or 'n'.")
    

if __name__ == "__main__":
    main()