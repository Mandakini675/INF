try:
    with open("article.txt","w") as f:
        para = input("Enter the patragrapg here:")
        f.write(para)

    
    longest=0
    longest_word=""
    with open("article.txt","r") as f:
        for line in f:
            l_words = line.strip().split()
            
            for each in l_words:
                if len(each)>longest:
                    longest_word = each 
                    longest = len(each)

        print(f"Longest Word :{longest_word}")
        print(f"Length   :{len(l_words)}")
except FileNotFoundError:
    print("\nfile not found !!!\n")