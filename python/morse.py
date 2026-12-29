#!/usr/bin/env python3
"""把文本编码成摩尔斯电码（字母间空格，单词间 /）。

用法:
    python3 morse.py SOS
    python3 morse.py hello world
"""
import sys

CODE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--",
    "4": "....-", "5": ".....", "6": "-....", "7": "--...",
    "8": "---..", "9": "----.",
}


def encode(text):
    words = []
    for word in text.upper().split():
        words.append(" ".join(CODE[ch] for ch in word if ch in CODE))
    return " / ".join(w for w in words if w)


def main():
    if len(sys.argv) < 2:
        print("用法: morse.py <文本...>")
        sys.exit(1)
    print(encode(" ".join(sys.argv[1:])))


if __name__ == "__main__":
    main()
