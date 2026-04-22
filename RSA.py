e = 17
d = 2753
n = 3233

message = "Congrats you win hehe"
encrypted = [pow(ord(c), e, n) for c in message]
print(encrypted)

# verify first character
print(pow(encrypted[0], d, n))  # should give 67
print(chr(67))

decrypted = ''.join(chr(pow(c, d, n)) for c in encrypted)
print("Decrypted:", decrypted)