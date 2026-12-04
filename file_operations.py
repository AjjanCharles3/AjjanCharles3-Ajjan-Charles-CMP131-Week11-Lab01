#Student name - Charles Ajjan
#Course number  - cmp 131
#Week number - week 11
#Lab number - 01
#Assignment - Files Operations
#Date - 12/3/2026

def main():
    print("Diary")
    
    file = open("my_file.txt", "w")
    file.write("This is my first line of text.\n")
    file.write("I am writing text into a file with python!\n")
    file.close()
    
    with open("my_file.txt", "a") as file:
        file.write("I am continuing to learn how to write into a txt file!\n")
        file.write("This line was appended to the file.\n")
        
        print("Welcome to your Diary... Please Write Away! (Type 'exit!' to finish)")
        while True:
            user = input("> ")
            if user == "exit!":
                break
            file.write(user + "\n")
            
    file = open("my_file.txt", "r")
    text = file.read()
    file.close()
    
    print("\n--- Your Diary Entries ---")
    print(text)

main()