import string

alphabet = string.ascii_lowercase


def caesar_bruteforce(ciphertext):
    ciphertext = ciphertext.lower()

    for shift in range(26):
        result = ""
        for ch in ciphertext:
            if ch in alphabet:
                idx = alphabet.index(ch)
                result += alphabet[(idx - shift) % 26]
            else:
                result += ch
        print(f"Shift {shift:2}: {result}")


# example
caesar_bruteforce("qi like beans")
