print("Welcome to the quiz game !")
print("There will be 5 questions")
print("If you give all correct answers you will win !")
while True:
    number_1 = input("What was Hitler's proffesion before dictatorship ? ")   
    if number_1 == "painter":
        print("Get ready for the next one ...")
    else:
        print("Wrong answer...")
        print("you lost....")
        break
    number_2 =input("Where is area 51 ?")
    if number_2 == "USA":
        print("done well..")
    else:
        print("Wrong answer...")
        print("you lost....")
        break
    number_3 =input("In what university Mark Zukarbark studied in ?")
    if number_3 == "Harvard":
        print("Nice...")
    else:
        print("Wrong answer...")
        print("you lost....")
        break
    number_4 =input("Who is the founder of Amazon ?")
    if number_4 == "Jeff bejos":
        print("only one left...")
    else:
        print("Wrong answer...")
        print("you lost....")
        break
    number_5 =input("What is the fastest computer in the world ?")
    if number_5 == "Quantum":
        print("Congratulations You've won!!!!!!")
        break
    else:
        print("Wrong answer...")
        print("you lost....")
        break
    
    