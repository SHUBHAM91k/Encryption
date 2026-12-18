# Encryption
A simple Python program that turns normal messages into secret code and turns them back using a number key.
# Secret Message Encoder & Decoder 🔐

A simple Python program that hides your text messages by turning them into random-looking secret code and decodes them back using a secret number key.

## How It Works
- **Shifts your letters:** Uses a number key (`1–100`) to change each character into a different keyboard character.
- **Adds random characters:** Puts 3 random characters at the start and 2 random characters after every real character so it looks like gibberish.
- **Decodes easily:** Removes the extra random characters and shifts the letters back to show your original message.

## Features
- Easy menu: **Encode**, **Decode**, or **Exit**.
- Checks for wrong inputs so the program doesn't crash.
- No extra downloads needed (uses only built-in Python tools).

## How to Run
You need **Python 3.10 or newer**. Run this in your terminal:
```bash
python your_filename.py
