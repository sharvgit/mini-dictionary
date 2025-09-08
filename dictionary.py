#############  DICTIONARY ################

dictionary_data={}
while True:
    print("\n DICTIONARY OPERATIONS")
    print("1.ADD A WORD TO DICTIONARY")
    print("2.SEARCH FOR MEANING")
    print("3.DISPLAY ALL WORDS")
    print("4.UPDATE MEANING")
    print("5.DELETE A WORD ")
    print("6.EXIT")

    choice=int(input("ENTER THE CHOICE:"))
    if choice==1:
        word =input("ENTER A WORD :")
        meaning=input(" ENTER A MEANING :")
        dictionary_data[word]=[meaning]
        print(dictionary_data)
        print("WORD ADDED SUCESSFULLY IN THE DICTIONARY")
    elif choice==2:
        if word in dictionary_data: 
           word=input("ENTER A WORD TO SEARCH :")
           print("MEANING:",dictionary_data[word])
        else:
            print("WORD IS NOT FOUND IN THE DICTIONARY")
    elif choice==3:
        if word in dictionary_data:
         print(dictionary_data.items())
        else:
            print("DICTIONARY IS EMPTY") 
    elif choice==4:
        if word in dictionary_data:
          word =input("ENTER A WORD TO UPDATE:")
          meaning=input("ENTER A MEANING TO UPDATE:")
          dictionary_data[word] =meaning
          print(" WORD OF MEANING SUCCESSFULLY UPDATED")
        else:
          print("WORD IS NOT FOUND IN THE DICTIONARY")
    elif choice==5:
        if word in dictionary_data:
           word =input ("ENTER A WORD TO DELETE:")
           dictionary_data.pop(word)
           print("WORD DELETED SUCESSFULLY")
        else:   
           print("WORD NOT FOUND IN THE DICTIONARY")
    elif choice==6:
        print("EXIT FROM THE DICTIONARY")
        break        
           
        

