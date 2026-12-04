import json
import urllib.request
import urllib.error

BASE = "http://127.0.0.1:5000/api"

# (tên, đường dẫn, dữ liệu gửi, field kết quả, kết quả mong đợi)
TESTS = [
    ("Caesar encrypt",    "/caesar/encrypt",    {"plain_text": "HUTECH", "key": "3"},   "encrypted_message", "KXWHFK"),
    ("Caesar decrypt",    "/caesar/decrypt",    {"cipher_text": "KXWHFK", "key": "3"},  "decrypted_message", "HUTECH"),

    ("Vigenere encrypt",  "/vigenere/encrypt",  {"plain_text": "HUTECH", "key": "ABC"}, "encrypted_text", "HVVEDJ"),
    ("Vigenere decrypt",  "/vigenere/decrypt",  {"cipher_text": "HVVEDJ", "key": "ABC"}, "decrypted_text", "HUTECH"),

    ("RailFence encrypt", "/railfence/encrypt", {"plain_text": "HUTECHUNIVERSITY", "key": "3"}, "encrypted_text", "HCISUEHNVRIYTUET"),
    ("RailFence decrypt", "/railfence/decrypt", {"cipher_text": "HCISUEHNVRIYTUET", "key": "3"}, "decrypted_text", "HUTECHUNIVERSITY"),

    ("Playfair matrix",   "/playfair/creatematrix", {"key": "MONARCHY"}, "playfair_matrix",
        [["M","O","N","A","R"],["C","H","Y","B","D"],["E","F","G","I","K"],["L","P","Q","S","T"],["U","V","W","X","Z"]]),
    ("Playfair encrypt",  "/playfair/encrypt",  {"plain_text": "HOMNAYHANHDONG", "key": "MONARCHY"}, "encrypted_text", "FHOANBBOOYHRYQ"),
    ("Playfair decrypt",  "/playfair/decrypt",  {"cipher_text": "FHOANBBOOYHRYQ", "key": "MONARCHY"}, "decrypted_text", "HOMNAYHANHDONG"),
        ("Transposition encrypt", "/transposition/encrypt", {"plain_text": "HUTECH", "key": "3"}, "encrypted_text", "HEUCTH"),
    ("Transposition decrypt", "/transposition/decrypt", {"cipher_text": "HEUCTH", "key": "3"}, "decrypted_text", "HUTECH"),
]


def post(path, payload):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return resp.status, json.loads(resp.read().decode("utf-8"))


for name, path, payload, field, expected in TESTS:
    print("=" * 60)
    print(name, "->", "POST", BASE + path)
    print("Gui di  :", json.dumps(payload, ensure_ascii=False))
    try:
        status, result = post(path, payload)
        print("Status  :", status)
        print("Tra ve  :", json.dumps(result, ensure_ascii=False))
        print("KET QUA :", "DUNG" if result.get(field) == expected else f"SAI (mong doi {expected})")
    except urllib.error.HTTPError as e:
        print(f"LOI HTTP {e.code}: kiem tra lai server / duong dan route")
    except urllib.error.URLError:
        print("LOI: khong ket noi duoc, server chua chay")