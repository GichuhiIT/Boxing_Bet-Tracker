from datetime import date 

def create_bet(fighter, opponent, amount, odds, outcome):
    # Calculate profit or loss
    if outcome == "win":
        profit = (amount * odds) - amount
    else:
        profit = -amount

    # Create a bet dictionary
    bet = {
        "date": str(date.today()),
        "fighter": fighter,
        "opponent": opponent,
        "amount": amount,
        "odds": odds,
        "outcome": outcome,
        "profit": round(profit, 2)
    }

    return bet

# Example usage
new_bet = create_bet("Canelo Alvarez", "GGG", 500, 1.85, "win")
print(new_bet)
