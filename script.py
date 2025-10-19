import os.path
import sys
import logging

LOG_FORMAT = '%(levelname)s | %(asctime)s | %(processName)s | %(message)s'
LOG_LEVEL = logging.DEBUG
LOG_DIR = 'log'
LOG_FILE = LOG_DIR + '/lucky.log'

decrypt_dict = {
    100: ".", 101: "'", 102: "!", 103: "-", 90: "s", 91: "t", 92: "u", 93: "v",
    94: "w", 95: "x", 96: "y", 97: "z", 98: " ", 99: ",", 32: "k", 33: "l",
    34: "m", 35: "n", 36: "o", 37: "p", 38: "q", 39: "r", 30: "i", 31: "j",
    13: "b", 14: "c", 15: "d", 16: "e", 17: "f", 18: "g", 19: "h", 10: "Y",
    11: "Z", 12: "a", 64: "S", 65: "T", 66: "U", 67: "V", 68: "W", 69: "X",
    60: "O", 61: "P", 62: "Q", 63: "R", 45: "J", 46: "K", 47: "L", 48: "M",
    49: "N", 40: "E", 41: "F", 42: "G", 43: "H", 44: "I", 56: "A", 57: "B",
    58: "C", 59: "D"
}

encrypt_dict = {
    ".": 100, "'": 101, "!": 102, "-": 103, "s": 90, "t": 91, "u": 92, "v": 93,
    "w": 94, "x": 95, "y": 96, "z": 97, " ": 98, ",": 99, "k": 32, "l": 33,
    "m": 34, "n": 35, "o": 36, "p": 37, "q": 38, "r": 39, "i": 30, "j": 31,
    "b": 13, "c": 14, "d": 15, "e": 16, "f": 17, "g": 18, "h": 19, "Y": 10,
    "Z": 11, "a": 12, "S": 64, "T": 65, "U": 66, "V": 67, "W": 68, "X": 69,
    "O": 60, "P": 61, "Q": 62, "R": 63, "J": 45, "K": 46, "L": 47, "M": 48,
    "N": 49, "E": 40, "F": 41, "G": 42, "H": 43, "I": 44, "A": 56, "B": 57,
    "C": 58, "D": 59
}

def encrypt(message):
    """
        receives an input from the user and encrypts it and puts it in the file:
        encrypted_msg.txt
        :param message the user input string
        :return: encrypted_message
        """
    open("encrypted_msg.txt", "w").close()
    encrypted_message = ""
    if message:
        size = len(message)
        try:
            for i in range(size - 1):
                encrypted_message += str(encrypt_dict[message[i]]) + ","
            encrypted_message += str(encrypt_dict[message[size - 1]])
            with open("encrypted_msg.txt", "w", encoding="utf-8") as File:
                File.write(encrypted_message)
        except KeyError:
            encrypted_message = "Invalid input"
    return encrypted_message

def decrypt():
    """
    decrypt the cipher in the file: encrypted_msg.txt
    :return: decrypted_message
    """
    with open("encrypted_msg.txt", "r", encoding="utf-8") as F:
        content = F.read()
    if not os.path.exists("encrypted_msg.txt"):
        logging.error("encrypted_msg.txt does not exist")
    decrypted_message = ""
    if content:
        try:
            numbers = [int(x) for x in content.split(",")]
            for num in numbers:
                decrypted_message += decrypt_dict[num]
        except (KeyError, ValueError):
            decrypted_message = "Invalid cipher"
    return decrypted_message

def main():
    """
    main function
    receives operation type from user and executes the operation
    """
    if len(sys.argv) < 2:
        print("You need to insert the operation you would like to have before starting the program")
        sys.exit(1)

    operation = sys.argv[1]
    if operation == "encrypt":
        message = input("Please enter your message: ")
        if encrypt(message) == "Invalid input":
            print("Invalid input")
    elif operation == "decrypt":
        print(decrypt())
    else:
        print("Invalid mode")

if __name__ == "__main__":
    action = sys.argv[1]
    if not os.path.exists("encrypted_msg.txt") and action == "encrypt":
        with open("encrypted_msg.txt", "w", encoding="utf-8") as f:
            f.write("")
    if not os.path.exists("encrypted_msg.txt"):
        print("encrypted_msg.txt does not exist")
    else:
        with open("encrypted_msg.txt", "r", encoding="utf-8") as file:
            tmp = file.read()
        valid_str1 = "Hello, nice to meet you!!!"
        valid_str2 = ""
        valid_str3 = "89**&"
        encrypt(valid_str1)
        assert decrypt() == valid_str1
        encrypt(valid_str2)
        assert decrypt() == valid_str2
        assert encrypt(valid_str3) == "Invalid input"
        with open("encrypted_msg.txt", "w", encoding="utf-8") as file:
            file.write(valid_str3)
        assert decrypt() == "Invalid cipher"
        with open("encrypted_msg.txt", "w", encoding="utf-8") as file:
            file.write(tmp)
        main()
