"""Task 1"""

# file_name=input("Enter a file name: ")
# try:
#     file=open(file_name)
# except FileNotFoundError:print("Fayl tapılmadı")

"""Task 2"""

# try:
#     log=open("log.txt","r")
# except FileNotFoundError:
#     log=open("log.txt","x")
#     log=open("log.txt","r")

# log_txt=log.readlines()

# for line in log_txt:
#     if "Error" in line:print(line)

"""Task 3"""

# try:
#     file=open("file.txt","a")
#     file.write("Main informations")
# except PermissionError:print(PermissionError)

"""Task 4"""

# CSV=open("CSV","r")
# CSV_txt=CSV.readlines()
# sum=0

# for line in CSV_txt:
#     try:
#         sum+=int(line)
#     except ValueError:
#         continue

# print(sum)

"""Task 5"""

# file=open("CSV","r")
# file_lines=file.readlines()
# new_txt=""

# for line in file_lines:
#     if line!="\n":new_txt+=line

# new_file=open("new_file","a")
# new_file.write(new_txt)

"""Tesk 6"""

# file_name=input("Enter a file name: ")
# try:
#     file=open(file_name)
# except FileNotFoundError:
#     default=open("default","r")
#     for line in default.readlines():print(line)

"""Task 7"""
# import json

# try:
#     with open("json.json", "r") as f:
#         data = json.load(f)
# except FileNotFoundError:
#     print("Failed to open JSON")
# except json.JSONDecodeError:print("Failed to decode JSON")

"""Task 8"""

# try:
#     file1=open("CSV")
#     file2=open("file1")
#     file3=open("default")
# except FileNotFoundError:pass

"""Task 9"""

# word=input("Enter a word: ")

# file=open("file","r")
# found=False
# for line in file.readlines():
#     if word in line:
#         print("Word Found!")
#         found=True

# if not found:print("Not Found")

"""Task 10"""

# try:
#     file=open("file","r")
#     new_file_txt=file.read()
#     new_file=open("new_file","a")
#     new_file.write(new_file_txt)
# except FileNotFoundError:print("Destination Error")
