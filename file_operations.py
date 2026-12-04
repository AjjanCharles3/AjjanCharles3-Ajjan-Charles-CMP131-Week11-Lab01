#Student name - Charles Ajjan
#Course number  - cmp 131
#Week number - week 11
#Lab number - 01
#Assignment - Files Operations
#Date - 12/3/2026



file= open("my_file.txt", "w")
file.write("I am writting text into a file with python!\n")
file.close()

with open("my_file.txt", "a") as file:
file.write("I am continueing to learn how to write 
           into a file into a txt file from python!")
