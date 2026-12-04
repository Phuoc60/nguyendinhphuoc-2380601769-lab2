class TranspositionCipher:
    def __init__(self):
        pass

    def encrypt(self, text, key):
        encrypted_text = ''
        for col in range(key):
            pointer = col
            while pointer < len(text):
                encrypted_text += text[pointer]
                pointer += key
        return encrypted_text

    def decrypt(self, text, key):
        n = len(text)
        # độ dài của từng cột khi mã hoá
        lengths = [len(range(c, n, key)) for c in range(key)]
        columns = []
        start = 0
        for length in lengths:
            columns.append(text[start:start + length])
            start += length
        # ghép lại theo hàng ngang
        return ''.join(columns[i % key][i // key] for i in range(n))