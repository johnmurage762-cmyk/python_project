import hashlib

def crack_hash(target_hash, wordlist):
    print(f"\nAttempting to crack: {target_hash}\n")

    for word in wordlist:
        word = word.strip()
        hashed_word = hashlib.md5(word.encode()).hexdigest()

        print(f"Trying: {word} --> {hashed_word}")

        if hashed_word == target_hash:
            print(f"\n[+] Password found: {word}")
            return word

    print("\n[-] Password not found in wordlist.")
    return None

wordlist = ["password", "123456", "admin", "letmein", "qwerty", "secret"]

target = hashlib.md5("admin".encode()).hexdigest()
print(f"Target hash: {target}")

crack_hash(target, wordlist)