# Catch and Dodge

A small 2D fruit farm game made with Python and Pygame. Catch the fruit and dodge the black rocks.

![Game Screenshot](Screenshot1.png)

![Game Screenshot](Screenshot2.png)

## Features

- Five fruits: apple, mango, orange, watermelon and banana
- Three lives, score and saved high score
- Speed increases every 10 points (limit +3)
- Start screen, pause and restart

## Controls

- Left / Right arrows: move the basket
- Space: pause or continue
- Enter: start, or restart after game over
- Esc: quit

## Play on Windows

Download `CatchAndDodge.exe` from the Releases page and double-click it.

## Run from source (Windows, Git Bash)

```bash
git clone https://github.com/sulani949/catch-and-dodge.git
cd catch-and-dodge
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
python src/main.py
```
