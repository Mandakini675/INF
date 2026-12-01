with open("article.txt", "w") as f:

    para = input("Enter the paragraph: ")
    f.write(para + "\n")
try:
    
    with open("article.txt", "r") as f:
        total_vowels = 0
        total_consonants = 0
        for line in f:
            for ch in line:
                
                if ch.isalpha():
                    if ch.lower() in "aeiou":
                        total_vowels += 1
                    else:
                        total_consonants += 1

    print("\nCharacter Analysis")
    print("-------------------------")
    print(f"Total Vowels: {total_vowels}")
    print(f"Total Consonants: {total_consonants}")

except FileNotFoundError:
    print("paragraph.txt file is not found.")