'''

1. How to read a file
2. How to write into a file
3. How to append a data inside a file


open("filePath", "mode")

mode -

r - read
r+ - read + write
a - append
w - write(Overwrite)
w+  - Write + Read

read() - It will read the complete data from a file and return the enitre data
readline()
readlines()
write()

'''


# How to create a file and write the data inside a file
'''
file = open("data.txt", "w")
file.write("This is a file concept in Python \n")
file.write("We are in a AI LLM testing")
file.close()
'''

# How to read the data from a file - pdf

fileData = open("data.txt", "r")

#contents = fileData.read()
#print(contents)
line1 = fileData.readlines()
fileData.close()
fileData1 = open("data.txt", "r")
lines = fileData1.readline()
print(line1)
print(lines)
fileData.close()



# with statement


with open("data.pdf", "w") as files:
    files.write("This is a simple with statement")
  #  print(files.read())


with open("data.pdf", "r") as readfile:
    print(readfile.read())

# class-inheritance








