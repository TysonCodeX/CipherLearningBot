# =========================
# A1Z26
# =========================

def a1z26_encode(text):
    result = []

    for char in text.upper():
        if char.isalpha():
            result.append(str(ord(char) - ord("A") + 1))
        elif char.isspace():
            result.append("/")
        else:
            result.append(char)

    return " ".join(result)


def a1z26_decode(code):
    result = []

    for item in code.split():
        if item == "/":
            result.append(" ")
        elif item.isdigit() and 1 <= int(item) <= 26:
            result.append(chr(ord("A") + int(item) - 1))
        else:
            result.append(item)

    return "".join(result)


# =========================
# ATBASH
# =========================

def atbash(text):
    result = []

    for char in text:
        if char.isalpha():
            if char.isupper():
                result.append(
                    chr(ord("Z") - (ord(char) - ord("A")))
                )
            else:
                result.append(
                    chr(ord("z") - (ord(char) - ord("a")))
                )
        else:
            result.append(char)

    return "".join(result)


# =========================
# MORSE
# =========================

MORSE_CODE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..",
    "E": ".", "F": "..-.", "G": "--.", "H": "....",
    "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.",
    "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",

    "0": "-----", "1": ".----", "2": "..---", "3": "...--",
    "4": "....-", "5": ".....", "6": "-....", "7": "--...",
    "8": "---..", "9": "----.",

    ".": ".-.-.-",
    ",": "--..--",
    "?": "..--..",
    "!": "-.-.--",
}


def morse_encode(text):
    result = []

    for char in text.upper():
        if char == " ":
            result.append("/")
        elif char in MORSE_CODE:
            result.append(MORSE_CODE[char])
        else:
            result.append(char)

    return " ".join(result)


def morse_decode(code):
    reverse_morse = {value: key for key, value in MORSE_CODE.items()}
    result = []

    for item in code.split():
        if item == "/":
            result.append(" ")
        elif item in reverse_morse:
            result.append(reverse_morse[item])
        else:
            result.append(item)

    return "".join(result)
