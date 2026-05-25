import random
from colorama import init, Fore, Style

init(autoreset=True)

def get_ai_choice(player_history):
    moves = ['rock', 'paper', 'scissors']
    wins_to = {'rock': 'paper', 'paper': 'scissors', 'scissors': 'rock'}

    if len(player_history) < 3:
        return random.choice(moves)

    recent = player_history[-8:]
    counts = {m: recent.count(m) for m in moves}
    predicted = max(counts, key=counts.get)

    if random.random() < 0.25:
        return random.choice(moves)

    return wins_to[predicted]

def get_winner(player, ai):
    beats = {'rock': 'scissors', 'paper': 'rock', 'scissors': 'paper'}
    if player == ai:
        return 'draw'
    elif beats[player] == ai:
        return 'player'
    else:
        return 'ai'

def play():
    icons = {'rock': '✊', 'paper': '✋', 'scissors': '✌️'}
    scores = {'player': 0, 'ai': 0, 'draw': 0}
    player_history = []
    round_num = 0

    print(Fore.CYAN + Style.BRIGHT + "\n=== Rock Paper Scissors vs AI ===")
    print(Fore.WHITE + "The AI learns your patterns. Can you beat it?\n")

    while True:
        print(
            Fore.GREEN + f"You: {scores['player']}  " +
            Fore.RED + f"AI: {scores['ai']}  " +
            Fore.YELLOW + f"Draws: {scores['draw']}"
        )
        print(Fore.WHITE + "\nYour move: " +
              Fore.CYAN + "(r)ock  (p)aper  (s)cissors  " +
              Fore.RED + "(q)uit")

        raw = input(Fore.WHITE + "> ").strip().lower()

        if raw in ('q', 'quit', 'exit'):
            print(Fore.CYAN + Style.BRIGHT + f"\nFinal Score — You: {scores['player']}  AI: {scores['ai']}  Draws: {scores['draw']}")
            if scores['player'] > scores['ai']:
                print(Fore.GREEN + Style.BRIGHT + "You win overall! The AI will remember this.")
            elif scores['ai'] > scores['player']:
                print(Fore.RED + Style.BRIGHT + "AI wins overall. Better luck next time.")
            else:
                print(Fore.YELLOW + Style.BRIGHT + "It's a tie overall. Well played.")
            break

        move_map = {'r': 'rock', 'p': 'paper', 's': 'scissors',
                    'rock': 'rock', 'paper': 'paper', 'scissors': 'scissors'}

        if raw not in move_map:
            print(Fore.RED + "Invalid input. Try r, p, or s.\n")
            continue

        player = move_map[raw]
        