def text_to_morse(text):
    """
    Converts a string of text into Morse code.
    """

    MORSE_CODE_DICT = {
        'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
        'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
        'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
        'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
        'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
        'Z': '--..',
        '1': '.----', '2': '..---', '3': '...--', '4': '....-', '5': '.....',
        '6': '-....', '7': '--...', '8': '---..', '9': '----.', '0': '-----',
        ',': '--..--', '.': '.-.-.-', '?': '..--..', '/': '-..-.', '-': '-....-',
        '(': '-.--.', ')': '-.--.-', ' ': '/'
    }

    text = text.upper()
    morse_output = []

    for char in text:
        if char in MORSE_CODE_DICT:
            morse_output.append(MORSE_CODE_DICT[char])
        else:
            morse_output.append(char)

    return ' '.join(morse_output)


def main():
    print("--- Welcome to the Text-to-Morse Converter ---")
    print("Type your message below. (Letters, numbers, and basic punctuation)")

    while True:
        user_input = input("\nEnter text to convert: ")

        if not user_input.strip():
            print("Please enter some text.")
            continue

        result = text_to_morse(user_input)
        print(f"\nMorse Code: {result}")
        print("-" * 30)

        # check if user wants to go again
        choice = input("Convert another? (Y/N): ").strip().upper()
        if choice != 'Y':
            print("Goodbye! ..-. .- .-. . .-- . .-.. .-..")
            break

if __name__ == "__main__":
    main()