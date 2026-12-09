#Student name - Nicole Ajjan
#Course number - CMP 131
#Week number - Week 11
#Lab number - 01
#Assignment - Files Operations
#Date - 12/3/2026

def main():
    print("File")
    
    # Open the file in write mode ('w') and write initial lines
    file = open("file.txt", "w")
    file.write("This is my first line of text.\n")
    file.write("I am writing in python!\n")
    
    person = input("Please Type to fill in this file...\n")
    file.write(person + "\n")
    file.close()

    # Open the file in append mode ('a') using a 'with' block (automatically closes the file)
    with open("file.txt", "a") as file:
        file.write("I am learning how to write into a text file!\n")
        file.write("This line was appended to the file.\n")

    # Open the file in read mode ('r') and print its contents
    file = open("file.txt", "r")
    text = file.read()
    file.close()
    print(text)

main()
