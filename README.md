🧠 CipherQuest

A beginner-friendly Telegram bot for learning and using simple classical ciphers.

CipherQuest currently supports:

- 🔢 A1Z26
- 🪞 Atbash
- 📻 Morse Code

The project is written in Python and demonstrates how multiple ".py" files can work together as one Telegram bot.

---

✨ Features

🔢 A1Z26

- 📚 Learn
- 🔐 Encode
- 🔓 Decode

Example:

HELLO → 8 5 12 12 15

🪞 Atbash

- 📚 Learn
- 🔐 Encode
- 🔓 Decode

Example:

HELLO → SVOOL

📻 Morse Code

- 📚 Learn
- 🔐 Encode
- 🔓 Decode

Example:

HELLO → .... . .-.. .-.. ---

🧭 Navigation

- 🔙 Back
- 🏠 Main Menu
- Multiple messages can be encoded or decoded without reopening the mode.

---

📁 Project Structure

CipherLearningBot/
│
├── bot.py          # Telegram bot, menus and navigation
├── ciphers.py      # A1Z26, Atbash and Morse Code logic
├── required.txt    # Python dependencies
├── .env            # Bot token (DO NOT upload)
├── .gitignore      # Keeps private files out of Git
└── README.md       # Project documentation

---

💡 One Bot Can Use Multiple Python Files

If you're new to Python, you might think that one bot needs everything inside one huge ".py" file.

It doesn't.

Python allows you to split your project into multiple files and import code from them.

In CipherQuest:

bot.py
   ↓
imports
   ↓
ciphers.py

"bot.py" handles the Telegram side of the application, while "ciphers.py" contains the cipher functions.

Both files work together as one Telegram bot.

This makes the project easier to understand, maintain and expand.

---

🛠️ Requirements

- Python 3.10+
- A Telegram account
- A Telegram bot token from BotFather
- Internet connection

---

📦 Installation

Clone the repository:

git clone https://github.com/TysonCodeX/CipherLearningBot.git
cd CipherLearningBot

Install the dependencies:

pip install -r required.txt

---

🔐 Bot Token Setup

Create a file named:

.env

Inside it, add:

BOT_TOKEN=YOUR_BOT_TOKEN_HERE

Replace "YOUR_BOT_TOKEN_HERE" with your actual Telegram bot token.

⚠️ Important

Never publish your real bot token on GitHub.

The ".gitignore" file already prevents ".env" from being tracked.

If you accidentally expose your bot token, immediately revoke/regenerate it through Telegram's BotFather.

---

▶️ Run the Bot

Start CipherQuest with:

python bot.py

You should see:

🧠 CipherQuest is running...

Then open your Telegram bot and use:

/start

---

🧠 Learning Shortcuts

A1Z26

Useful anchor points:

A = 1
E = 5
J = 10
O = 15
T = 20
Y = 25

Use these as reference points and count forward or backward.

Example:

H = 8
M = 13
R = 18
W = 23
Z = 26

---

Atbash

Easy formula:

Opposite letter = 27 − alphabet position

Useful pairs:

A ↔ Z
E ↔ V
J ↔ Q
O ↔ L
T ↔ G
Y ↔ B

Example:

HELLO → SVOOL

---

Morse Code

Start with the simplest patterns:

E = .
T = -

I = ..
M = --
A = .-
N = -.

S = ...
O = ---

H = ....

A useful trick:

. = E
- = T

Then keep building the patterns.

Example:

HELLO
.... . .-.. .-.. ---

---

🧪 Current Status

CipherQuest currently includes:

- [x] A1Z26
- [x] Atbash
- [x] Morse Code
- [x] Learn sections
- [x] Encode
- [x] Decode
- [x] Multiple-message support
- [x] Back navigation
- [x] Main Menu navigation
- [x] Split cipher engine
- [x] ".env" protection
- [x] GitHub-ready structure

🚧 Planned for the Future

The following features are intentionally being saved for later:

- 🎯 Practice
- ⚔️ Challenge
- 📊 My Progress

---

🐛 Troubleshooting

Bot token error

If you see:

BOT_TOKEN is missing from .env

Make sure ".env" exists in the project folder and contains:

BOT_TOKEN=YOUR_BOT_TOKEN_HERE

Import error

If Python cannot find "ciphers.py", make sure both files are in the same folder:

bot.py
ciphers.py

Then run:

python bot.py

Still stuck?

Don't hesitate to ask ChatGPT for help.

When asking for help, copy the exact error message from your terminal. It makes troubleshooting much easier.

---

📚 Learning Purpose

CipherQuest is also a small learning project.

It demonstrates:

- Python functions
- Python modules
- Imports
- Telegram bot development
- Inline keyboards
- Callback queries
- Message handlers
- Environment variables
- Git and GitHub
- Basic project organization

You don't need to be an expert programmer to start building.

Learn one piece at a time. 🧠🔥

---

⚠️ Disclaimer

The ciphers included in CipherQuest are classical/educational ciphers.

They should not be considered secure modern encryption for protecting sensitive information.

This project is intended for learning, experimentation and fun.

---

❤️ Built With

- Python
- "python-telegram-bot"
- "python-dotenv"
- Telegram Bot API

Built as a learning project with the help of ChatGPT.

---

📜 License

This project is open source. You are welcome to study the code, experiment with it and build upon it.
