from cipher.caesar import ALPHABET

class CaesarCipher:
    def __init__(self):
        self.alphabet = ALPHABET

    def encrypt_text(self, text: str, key: int) -> str:
        n = len(self.alphabet)
        result = []
        for letter in text.upper():
            if letter in self.alphabet:
                result.append(self.alphabet[(self.alphabet.index(letter) + key) % n])
            else:
                result.append(letter)
        return "".join(result)

    def decrypt_text(self, text: str, key: int) -> str:
        n = len(self.alphabet)
        result = []
        for letter in text.upper():
            if letter in self.alphabet:
                result.append(self.alphabet[(self.alphabet.index(letter) - key) % n])
            else:
                result.append(letter)
        return "".join(result)
