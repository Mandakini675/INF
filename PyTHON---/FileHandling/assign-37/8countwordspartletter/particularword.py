try :
    with open("article.txt","w") as f:
        n = int(input("Enter no of lines "))
        for i in range(n):
            line = input("ENTER lines :")
            f.write(line + "\n")

    
    with open("article.txt","r") as f:
        search_ch = input("Enter the character to search :")
        occurance = 0
        for line in f:
            for word in line.strip().split():
                if word.startswith(search_ch):
                    occurance +=1
        print(f"Words starting with '{search_ch}': {occurance}")
        
except FileNotFoundError:
    print("FILE NOT FOUND \n")