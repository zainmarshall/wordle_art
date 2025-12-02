from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# Load word list
with open('words.txt', 'r') as f:
    WORD_LIST = [word.strip().upper() for word in f.readlines() if len(word.strip()) == 5]

def get_color_pattern(guess, target):
    """
    Calculate the color pattern for a guess given the target word.
    Returns a list of colors: 'green', 'yellow', or 'grey'
    """
    result = ['grey'] * 5
    target_list = list(target)
    guess_list = list(guess)
    
    # First pass: mark greens
    for i in range(5):
        if guess_list[i] == target_list[i]:
            result[i] = 'green'
            target_list[i] = None
            guess_list[i] = None
    
    # Second pass: mark yellows
    for i in range(5):
        if guess_list[i] is not None:
            if guess_list[i] in target_list:
                result[i] = 'yellow'
                target_list[target_list.index(guess_list[i])] = None
    
    return result

def find_word_for_pattern(target_word, desired_pattern):
    """
    Find a word that produces the desired color pattern when guessed against target_word.
    desired_pattern can include 'yellow-green' which means either 'yellow' or 'green' is acceptable.
    """
    for word in WORD_LIST:
        pattern = get_color_pattern(word, target_word)
        # Check if pattern matches, accounting for 'yellow-green' wildcards
        match = True
        for i in range(5):
            if desired_pattern[i] == 'yellow-green':
                if pattern[i] not in ['yellow', 'green']:
                    match = False
                    break
            elif pattern[i] != desired_pattern[i]:
                match = False
                break
        if match:
            return word
    return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/solve', methods=['POST'])
def solve():
    data = request.json
    target_word = data.get('target_word', '').upper()
    grid = data.get('grid', [])  # 6 rows, each with 5 colors
    
    if len(target_word) != 5:
        return jsonify({'error': 'Target word must be 5 letters'}), 400
    
    results = []
    for row_index, row in enumerate(grid):
        if len(row) != 5:
            return jsonify({'error': f'Row {row_index + 1} must have 5 cells'}), 400
        
        word = find_word_for_pattern(target_word, row)
        if word:
            results.append({'row': row_index + 1, 'word': word})
        else:
            results.append({'row': row_index + 1, 'word': None, 'error': 'No word found'})
    
    return jsonify({'results': results})

if __name__ == '__main__':
    app.run(debug=True)
