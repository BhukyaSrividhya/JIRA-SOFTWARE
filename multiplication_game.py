import random
import time
import matplotlib.pyplot as plt

# Function to ask 10 multiplication questions
def play_game(player_name, questions, simulated_answers=None):
    start_time = time.time()
    for i in range(1, 11):
        a, b = questions[i-1]
        correct_answer = a * b
        print(f"Question {i}: {a} x {b} = ", end="")
        if simulated_answers:
            answer = simulated_answers[i-1]
            print(answer)
            time.sleep(random.uniform(0.5, 2.0))  # Simulate thinking time
        else:
            try:
                answer = int(input())
            except:
                answer = -1  # if invalid input
        
        if answer == correct_answer:
            print("Right!")
        else:
            print(f"Wrong. The answer is {correct_answer}.")
    
    end_time = time.time()
    total_time = round(end_time - start_time, 2)
    return total_time

# Function to award top 3 players
def award(results):
    # Sort by time (ascending)
    sorted_results = sorted(results, key=lambda x: x[1])
    
    print("\n🏆 Leaderboard:")
    for idx, (player, time_taken) in enumerate(sorted_results):
        prize = ""
        if idx == 0:
            prize = "🥇 Gold"
        elif idx == 1:
            prize = "🥈 Silver"
        elif idx == 2:
            prize = "🥉 Bronze"
        print(f"{player}: Time = {time_taken}s {prize}")
    
    # Visualization: always Player1 to Player10 order
    player_order = [f"Player{i}" for i in range(1, 11)]
    times_dict = {r[0]: r[1] for r in results}
    times = [times_dict[p] for p in player_order]
    
    plt.bar(player_order, times, color='skyblue')
    plt.xlabel("Players")
    plt.ylabel("Time Taken (s)")
    plt.title("Time Taken by Each Player")
    plt.show()

# Main Execution
if __name__ == "__main__":
    results = []
    num_players = 10
    for i in range(1, num_players + 1):
        name = f"Player{i}"
        print(f"\n{name}'s turn:")
        # Generate questions for this player
        questions = [(random.randint(1, 10), random.randint(1, 10)) for _ in range(10)]
        # Simulate answers: 50% correct, 50% random
        simulated_answers = []
        for a, b in questions:
            if random.random() < 0.5:
                simulated_answers.append(a * b)  # Correct answer
            else:
                # Random wrong answer, but not the correct one
                wrong = random.randint(1, 100)
                while wrong == a * b:
                    wrong = random.randint(1, 100)
                simulated_answers.append(wrong)
        total_time = play_game(name, questions, simulated_answers)
        results.append((name, total_time))
    
    award(results)
