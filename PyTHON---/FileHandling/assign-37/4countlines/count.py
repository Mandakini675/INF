with open("article.txt", "w") as f:

        n = int(input("Enter number of lines: "))

        for i in range(n):
            line = input("Enter line: ")
            f.write(line + "\n")
try:
    
    with open("article.txt", "r") as f:

        total_lines = 0
        total_words = 0
        total_characters = 0

        for line in f:
            total_lines += 1
            total_words += len(line.split())
            total_characters += len(line)

        print("-"*20)
        print(f"Total Lines: {total_lines}")
        print(f"Total Words: {total_words}")
        print(f"Total Characters: {total_characters}")
except FileNotFoundError:
    print("article.txt file is not found.")