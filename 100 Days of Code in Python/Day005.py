#----------Password Generator----------#
#-----Libraries-----#
import random
#-----Pre-defined lists-----#
alphabets = [
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'
]
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

special_characters = [
    '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', 
    '.', '/', ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', 
    '_', '`', '{', '|', '}', '~'
]
#-----Code-----#
alphabets_count = int(input("How many alphabets do you want? "))
numbers_count = int(input("How many numbers do you want? "))
characters_count = int(input("How many alphabets do you want? "))
password = ""
for i in range(alphabets_count):
    password+=random.choice(alphabets)
for i in range(numbers_count):
    password+=random.choice(numbers)
for i in range(characters_count):
    password+=random.choice(special_characters)
password = list(password)
random.shuffle(password)
password = "".join(password)
print(password)