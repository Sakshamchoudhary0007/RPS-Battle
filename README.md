# 🪨📄✂️ RPS Battle — Rock Paper Scissors Game (with AI Learning)

A fun and interactive **Rock–Paper–Scissors** game built using **Python and Tkinter**.  
This version includes a simple **AI opponent** that learns from your past moves and adapts its strategy to beat you over time!

---

## 🎮 Features

- 🧠 **AI Learning:** The computer analyzes your move history and predicts your next move.  
- 💻 **Graphical Interface:** Built with Tkinter for an easy-to-use and responsive GUI.  
- ⚡ **Scoreboard:** Keeps track of wins, losses, and draws.  
- 🔁 **Play Again Option:** Replay rounds without restarting the game.  
- 🚪 **Exit Confirmation:** Prevents accidental exits.

---

## 🧩 How It Works

1. Choose **Rock**, **Paper**, or **Scissors** using the buttons.  
2. The AI (“computer”) thinks for a second and then chooses its move.  
3. The game decides who wins and updates the scoreboard.  
4. The AI uses your previous choices to predict what you might pick next.

**AI Strategy:**  
- Keeps a history of your past moves.  
- Identifies your most frequent move.  
- Chooses the counter move next time.

---

## 🛠️ Requirements

Make sure you have **Python 3.x** installed.

No extra libraries are needed besides the built-in **tkinter** and **random** modules.

---

## 🚀 Run the Game

### Option 1 — Clone and Run

```bash
# Clone the repository
git clone https://github.com/Sakshamchoudhary0007/RPS-Battle.git

# Go into the folder
cd RPS-Battle

# Run the game
python rps_battle.py
