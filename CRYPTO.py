def caesar_decrypt(cypher_text, shift):
    plain_text = ""
    for char in cypher_text:
        if "A" <= char <="Z" :
            digit = (ord(char) - 65 - shift) % 26 + 65
            plain_text += chr(digit)
        elif "a" <= char <="z":
            digit = (ord(char) - 97 - shift) % 26 + 97
            plain_text += chr(digit)
        else:
            plain_text += char
    return plain_text
def caesar_encrypt(plain_text, shift):
    cypher_text = ""
    for char in plain_text:
        if "A" <= char <="Z" :
            digit = (ord(char) - 65 + shift) % 26 + 65
            cypher_text += chr(digit)
        elif "a" <= char <="z":
            digit = (ord(char) - 97 + shift) % 26 + 97
            cypher_text += chr(digit)
        else:
            cypher_text += char
    return cypher_text
def base64_decrypt(cypher_text):
    binary_string = ""
    plain_text = ""
    b64_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    cypher_text = cypher_text.replace("=", "")
    for e in cypher_text:
        if e not in b64_alphabet:
            return "Invalid Base64 string"
        else:
           digit = b64_alphabet.index(e)
           binary_digit = bin(digit)[2:].zfill(6)
           binary_string += binary_digit
    for i in range(0, len(binary_string), 8):
        byte = binary_string[i:i+8]
        if len(byte) < 8:
            break
        plain_text += chr(int(byte, 2))
    return plain_text

def base64_encrypt(plain_text):
    binary_string = ""
    cypher_text = ""
    b64_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    for char in plain_text:
        binary_digit = bin(ord(char))[2:].zfill(8)
        binary_string += binary_digit
    for i in range(0, len(binary_string), 6):
        sextet = binary_string[i:i+6]
        if len(sextet) < 6:
            sextet = sextet.ljust(6, '0')
        digit = int(sextet, 2)
        cypher_text += b64_alphabet[digit]
    while len(cypher_text) % 4 != 0:
        cypher_text += "="
    return cypher_text
def vingere_decrypt(cypher_text, key):
    plain_text = ""
    if len(key) < len(cypher_text):
        key = (key * (len(cypher_text) // len(key) + 1))[:len(cypher_text)]
    for a,b in zip(cypher_text,key):
        if "A" <= b <= "Z":
            shift = ord(b) - 65
        elif "a" <= b <= "z":
            shift = ord(b) - 97
        plain_text += caesar_decrypt(a, shift)
    return plain_text
def vingere_encrypt(plain_text, key):
    cypher_text = ""
    if len(key) < len(plain_text):
        key = (key * (len(plain_text) // len(key) + 1))[:len(plain_text)]
    for a,b in zip(plain_text,key):
        if "A" <= b <= "Z":
            shift = ord(b) - 65
        elif "a" <= b <= "z":
            shift = ord(b) - 97
        cypher_text += caesar_encrypt(a, shift)
    return cypher_text
def hex_decrypt(cypher_text):
    plain_text = ""
    for i in range(0, len(cypher_text), 2):
        byte = cypher_text[i:i+2]
        plain_text += chr(int(byte, 16))
    return plain_text
def hex_encrypt(plain_text):
    cypher_text = ""
    for char in plain_text:
        cypher_text += hex(ord(char))[2:].zfill(2)
    return cypher_text
x = input("if you wanna decode, press 1 then enter, if you wanna encode, press 2 then enter : ")
if x=='1':
    y=input("choose a decryption method \n 1.Caesar \n 2.Base64 \n 3.Vingere \n 4.Hex \n :")
    if y=='1':
        cypher_text = input("Enter the cypher text: ")
        shift = int(input("Enter the shift value: "))
        print("Decrypted text:", caesar_decrypt(cypher_text, shift))
    elif y=='2':
        cypher_text = input("Enter the cypher text: ")
        print("Decrypted text:", base64_decrypt(cypher_text))
    elif y=='3':
        cypher_text = input("Enter the cypher text: ")
        key = input("Enter the key: ")
        print("Decrypted text:", vingere_decrypt(cypher_text, key))
    elif y=='4':
        cypher_text = input("Enter the cypher text: ")
        print("Decrypted text:", hex_decrypt(cypher_text))
elif x=='2':
    y=input("choose an encryption method \n 1.Caesar \n 2.Base64 \n 3.Vingere \n 4.Hex \n :")
    if y=='1':
        plain_text = input("Enter the plain text: ")
        shift = int(input("Enter the shift value: "))
        print("Encrypted text:", caesar_encrypt(plain_text, shift))
    elif y=='2':
        plain_text = input("Enter the plain text: ")
        print("Encrypted text:", base64_encrypt(plain_text))
    elif y=='3':
        plain_text = input("Enter the plain text: ")
        key = input("Enter the key: ")
        print("Encrypted text:", vingere_encrypt(plain_text, key))
    elif y=='4':
        plain_text = input("Enter the plain text: ")
        print("Encrypted text:", hex_encrypt(plain_text))