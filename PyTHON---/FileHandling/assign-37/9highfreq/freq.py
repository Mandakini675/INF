with open("article.txt","w") as f:
    n = int(input("Enter the lines"))
    for i in range(n):
        data = input("ENTER THE DATA :")
        f.write(data + "\n")
"""
we can use f.read that stores whole data in string 
"""
try :
    freq ={}
    with open("article.txt","r") as f:
        for line in f:
            words = line.strip().split()  #its a list
            for wd in words:
                if wd in freq:
                    freq[wd] +=1
                else:
                    freq[wd] = 1

        freq_word =""
        highfreq = 0
        for key,val in freq.items():

            if val>highfreq:
                highfreq = val 
                freq_word = key 
    
    print(f"Most Frequently Used Word: {freq_word}")
    print(f"Frequency:{highfreq}")
except FileNotFoundError:
    print("FILE NOT FOUND \n")