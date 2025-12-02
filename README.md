# Wordle Art Generator 🎨

A Flask web application that helps you create artistic patterns with Wordle! Design your own color patterns and discover which words to guess to create that art.

## How It Works

1. **Enter the target word**: Input today's Wordle answer (the correct 5-letter word)
2. **Design your pattern**: Click on the 6×5 grid cells to cycle through colors:
   - Empty (no color)
   - Grey (letter not in word)
   - Yellow (letter in word, wrong position)
   - Green (letter in correct position)
3. **Get your words**: The app finds which 5-letter words you need to guess to create your designed pattern

## Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Run the Flask app
python app.py
```

Then open your browser to `http://127.0.0.1:5000`

## Features

- Interactive 6×5 grid matching Wordle's layout
- Click-to-cycle color selection (grey/yellow/green)
- Real-time word finding algorithm
- Uses comprehensive 5-letter word dictionary
- Clean, dark-themed UI matching Wordle's aesthetic

## Example

If the target word is "CRANE" and you want all grey squares in row 1, the app will find a word like "PLUMB" (assuming none of those letters appear in CRANE) that produces that pattern.

## Files

- `app.py` - Flask backend with word-finding logic
- `templates/index.html` - Interactive frontend
- `words.txt` - Dictionary of 5-letter words
- `requirements.txt` - Python dependencies

## Algorithm

The app uses Wordle's exact color-matching rules:
1. **Green**: Letter matches and is in correct position
2. **Yellow**: Letter exists in word but wrong position
3. **Grey**: Letter doesn't exist in word (or all instances already matched)

For each row pattern you design, it searches through the word list to find words that produce exactly that color pattern when guessed against your target word.
