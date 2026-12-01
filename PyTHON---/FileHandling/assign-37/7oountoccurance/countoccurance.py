try :
    with open("article.txt","w") as f:
        n = int(input("Enter no of lines "))
        for i in range(n):
            line = input("ENTER lines :")
            f.write(line + "\n")

    
    with open("article.txt","r") as f:
        search_word = input("Enter the word to search :")
        occurance = 0
        for line in f:
            for word in line.strip().split():
                if word == search_word:
                    occurance +=1
        print(f"{search_word} occurs {occurance} times in the {f.name} file.")
        
except FileNotFoundError:
    print("FILE NOT FOUND \n")