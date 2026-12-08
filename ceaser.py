import string


def encrypt(plain_text, shift):
    shift %= 26
    alphabet = string.ascii_lowercase

    part1 = alphabet[shift:]
    part2 = alphabet[:shift]
    shifted = part1 + part2

    table = str.maketrans(alphabet, shifted)
    encrypted = plain_text.translate(table)

    return encrypted