import string

def encode(content,shift):
    message = "" #encrypted message
    newOrd = 0 #new ascii for the encrypted message
    for i in content:
        oldOrd = ord(i) #creating oldord variable to do calculations
        if oldOrd in range(65,91): #if character is uppercase alphabet
            newOrd = oldOrd + shift
            if(newOrd>90):
                newOrd -= 26
        elif oldOrd in range(97,123): #if character is uppercase alphabet
                    newOrd = oldOrd + shift
                    if(newOrd>122):
                        newOrd -= 26
        else:   #if character is other than alphabet
             newOrd=oldOrd
        message+=chr(newOrd)
    print(message)

def decode(content,shift):
    message = "" #encrypted message
    newOrd = 0 #new ascii for the encrypted message
    for i in content:
        oldOrd = ord(i) #creating oldord variable to do calculations
        if oldOrd in range(65,91): #if character is uppercase alphabet
            newOrd = oldOrd - shift
            if(newOrd<65):
                newOrd += 26
        elif oldOrd in range(97,123): #if character is uppercase alphabet
                    newOrd = oldOrd - shift
                    if(newOrd<97):
                        newOrd += 26
        else:   #if character is other than alphabet
             newOrd=oldOrd
        message+=chr(newOrd)
    print(message)

user_choice = input("Enter 'encode' to encode and 'decode' to decode\n")
content = input("Enter content\n")
shift = int(input("Enter shift\n"))
if user_choice=='encode':
    encode(content=content,shift=shift)
elif user_choice == 'decode':
    decode(content=content,shift=shift)
else:
    print("please enter 'encode' or 'decode' to continue")