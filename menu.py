import os
import hashlib
import json

hashes = []

def opening_folder(): #it opens folder and then hashes files
    path = input()
    files = os.listdir(path)
    for i in files:
        dir_loc = os.path.join(path, i)
        with open(dir_loc,"rb")as f: #opening directory with our files to hash
            hashes.append(hashlib.file_digest(f,"sha256").hexdigest()) #hashing files and saving them in list


def hashing_files():
    print("write down your folder path")
    opening_folder()
    print("write name for your list of hashes")
    name = input()
    with open(f"{name}.json","w")as f:#changes python to json
        json.dump(hashes,f,indent=4)

def checking_integrity():
    print("write down name of list of hashes")
    name = input()
    if not(os.path.exists(f"{name}.json")):
        print("write correct path")
        checking_integrity()
    
    print("type name of directory to check")
    opening_folder()
    
    with open(f"{name}.json","r")as f: #changes json to python
        hashes1 = json.load(f)

    if hashes==hashes1:
        print("no change recorded")
        input()
    else:
        print("files were modified probably unsafe")
        input()

print("1)check integrity of existing hashes")
print("2)create new hash list")
ans = input()
if __name__ == "__main__":
    while True:
        if ans == "1":
            checking_integrity()
            break
        elif ans == "2":
            hashing_files()
            break
        else:
            print("please choose correct option")
            input()
