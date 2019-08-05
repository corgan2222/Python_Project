from string import *

lines = []
print("Enter sequence of lines: ")

while True:
    line = input("> ")
    if not line:
        break
    lines.append(line.upper())

print(lines)
