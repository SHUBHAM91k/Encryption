import random
import string
random_code=(list(string.ascii_uppercase
                +string.ascii_lowercase
                +string.digits
                +string.punctuation))

def random_values(count):
    return "".join(random.choices(random_code, k=count))
def encode(word,key):
    word=word.strip()
    nword=[random_values(3)]
    for char in word:
        if(32<=ord(char)<=126):
            shifted = (ord(char)-32+key)%95+32
            mword = chr(shifted)
        else:
            mword=chr(ord(char)+key)
        # nword.insert(0,mword)
        nword.append(mword)
        nword.append(random_values(2))
    print("Your encoded message is:-->","".join(nword),"\n\n")
def decode(word,key):
    word=word.strip()
    nword=[]
    tim=word[3:]
    for char in tim[::3]:
        if(32<=ord(char)<=126):
            shifted = (ord(char)-32-key)%95+32
            mword = chr(shifted)
        else:
            mword=chr(ord(char)-key)
        nword.append(mword)
    print("Your decoded message is:-->","".join(nword),"\n\n")
def main():
    print("Encryption")
    while True:
        try:
            what=int(input("1. Encode\n2. Decode\n0. Exit\n---------->>"))
        except ValueError:
            print("Please enter a number (0, 1, or 2).\n")
            continue
        match(what):
            case 0:
                print("Exiting")
                break
            case 1:
                word=input("\nEnter your message to encode(0. exit)-->")
                if word=="0":
                    print("Exiting")
                    break
                try:
                    key=int(input("Enter you key(1-100)-->"))
                    if not (1 <= key <= 100):
                        print("Key must be between 1 and 100.\n")
                        continue
                except ValueError:
                    print("Please enter a number (1-100).\n")
                    continue
                else:
                    encode(word,key)
            case 2:
                word=input("\nEnter your message to decode(0. exit)-->")
                if word=="0":
                    print("Exiting")
                    break
                try:
                    key=int(input("Enter you key(1-100)-->"))
                    if not (1 <= key <= 100):
                        print("Key must be between 1 and 100.\n")
                        continue
                except ValueError:
                    print("Please enter a number (1-100).\n")
                    continue
                else:
                    decode(word,key)
            case _:
                print("Wrong input!!\n")
main()