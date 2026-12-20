#Navigation Menu
name = input("Hello, visitor! Welcome to the Python Navigation Menu created by Len (Marcy)! Before we start, can I have your name? ")
print("Welcome,",name,"! You now have access to the Navigation Menu. Check it out!")

def elsa():
    print("That subtopic does not exist.")

def top():
    print("Thank you for visiting the",topic,"topic!\n")

def subtop():
    print("\n---------- Subtopics of",topic,"-----------")

def syn():
    print("\n-----------Syntax-----------")

def ex():
    print("\n-----------Example-----------")

def out():
    print("\n-----------Output-----------")

def note():
    print("\n-----------Note-----------")

def line():
    print("---------------------------------------------------------------------")

def space():
    print("\n\n\n\n\n\n\n\n")

def cod():
    while True:
        line = input()

        if line == "":
            break
        else:
            code.append(line)

def exe():
    allcodes = "\n".join(code)

    try:
        print("\n-----------Output:-----------")
        exec(allcodes)
    except Exception as e:
        print("Error:", e)

while True:
    space()
    print("       Python Navigation Menu")
    print("--------------Main Menu---------------")
    print("\n    1\t Print Statements")
    print("    2\t Variables")
    print("    3\t Operators")
    print("    4\t Conditionals")
    print("    5\t Loops")
    print("    6\t Lists")
    print("    7\t Functions")
    print("    8\t Enter Your Own Python Code")
    print("    0\t Exit Program\n")
    print("--------------------------------------")
    choice = input("Which number would you like to choose? ")

    if choice == "1":
        topic = "Print Statements"
        while True:
            space()
            print("----------------------------------------------------")
            print(">>> 1. Print Statements <<<")
            print("\tPrint statements are used to display information on the screen. In Python, the print() function is used to show the output of the code made.")
            subtop()
            print("\n    1.1\t Printing Text")
            print("    1.2\t Printing Numbers")
            print("    1.3\t Printing Multiple Values")
            print("    1.4\t Escape Characters")
            print("    0\t Back to Navigation Menu\n")
            print("----------------------------------------------------")
            sub = input("Which of the subtopic would you like to explore? ")
            if sub == "1.1":
                while True:
                    space()
                    print("/// 1.1 Printing Text \\\\\\")
                    print("This is used to display the text, sentences, or words.")
                    ex()
                    print("print(\"Hello, World!\")")
                    print("print(\"Try it yourself!\")")
                    out()
                    print("Hello, World!")
                    print("Try it yourself!")
                    note()
                    print("It will only display the text inside the quotation marks.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()       
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break
                        else:
                            break
                    line()                 
                    back = input("Would you like to go back to the Subtopic Menu of Print Statements? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()

            elif sub == "1.2":
                while True:
                    space()
                    print("/// 1.2 Printing Numbers \\\\\\")
                    print("This is used to display numbers.")
                    ex()
                    print("print(2)")
                    print("print(3.14159639)")
                    out()
                    print(2)
                    print(3.14159639)
                    note()
                    print("It will display the numbers even without quotation marks.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()  
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Print Statements? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()

            elif sub == "1.3":
                while True:
                    space()
                    print("/// 1.3 Printing Multiple Values \\\\\\")
                    print("This is used to display multiple values in one print() function.")
                    ex()
                    print("name = \"Moore\"")
                    print("age = 41")
                    print("print(\"His name is\",name,\"and he is\",age)")
                    out()
                    name = "Moore"
                    age = 41
                    print("His name is",name,"and he is",age)
                    note()
                    print("This will display the values as one sentence using commas. The name and age are called variables, this is where you assign values to it. You can proceed to the Variables Topic to learn more about it.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Print Statements? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()

            elif sub == "1.4":
                while True:
                    space()
                    print("/// 1.4 Escape Characters \\\\\\")
                    print("These allows you to format displayed text.\n")
                    print("Escape Character\t\t\tPurpose")
                    print("\\n\t\t\tCreates a new line")
                    print("\\t\t\t\tAdds a tab space")
                    print("\\r\t\t\tRemoves what is infront of it")
                    print("\\\\\t\t\tInserts a slash")
                    print("\\\"\t\t\tInserts a double quotation mark")
                    print("\\b\t\t\tOverwrites the letter before it")
                    ex()
                    print("print(\"New\\nLine\")")
                    print("print(\"Tab\\tSpace\")")
                    print("print(\"Return\\rCarriage\")")
                    print("print(\"Insert\\\\Slash\")")
                    print("print(\"Double Quota\\\"tion Mark\")")
                    print("print(\"Backsp\\bace\")")
                    out()
                    print("New\nLine")
                    print("Tab\tSpace")
                    print("Return\rCarriage")
                    print("Insert\\Slash")
                    print("Double Quota\"tion Mark")
                    print("Backsp\bace")
                    note()
                    print("Each of the escape character helps in formating the text inside the print() function.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()      
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Print Statements? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()

            elif sub == "0":
                top()
                break

            else:
                elsa()

    elif choice == "2":
        while True:
            topic = "Variables"
            space()
            print("----------------------------------------------")
            print(">>> 2. Variables <<<")
            print("\tVariables are used to store information or data. They allow programmers to save values and reuse them throughout the whole program.")
            subtop()
            print("\n    2.1\t Data Types")
            print("    2.2\t Declaring and Assigning Variables")
            print("    2.3\t Variable Naming Rules")
            print("    2.4\t Reassigning Variables")
            print("    2.5\t User Input")
            print("    2.6\t Type Conversion (Type Casting)")
            print("    0\t Back to Navigation Menu\n")
            print("----------------------------------------------")
            sub = input("Which of the subtopic would you like to explore? ")

            if sub == "2.1":
                while True:
                    space()
                    print("/// 2.1 Data Types \\\\\\")
                    print("Python has different data types depending on the information being stored.\n")
                    print("Data Type\t\tDescription\t\tExample")
                    print("integer\t\tWhole numbers\t\t\tage = 67")
                    print("float\t\tNumbers with decimal\t\tgwa = 89.44")
                    print("string\t\tText or characters\t\tfruit = \"Banana\"")
                    print("boolean\t\tTrue or False values\t\tis_alive = True")
                    print("\nprint(age)")
                    print("print(gwa)")
                    print("print(fruit)")
                    print("print(is_alive)")
                    out()
                    age = 67
                    gwa = 89.44
                    fruit = "Banana"
                    is_alive = True
                    print(age)
                    print(gwa)
                    print(fruit)
                    print(is_alive)
                    note()
                    print("These variables can be reused throughout the whole program without needing to retype the value over and over again.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()     
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break 
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Variables? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()                

            elif sub == "2.2":
                while True:
                    space()
                    print("/// 2.2 Declaring and Assigning Variables \\\\\\")
                    print("A variable is created when assigning a value to it using the equal sign (=).\n")
                    ex()
                    print("color = \"red\"")
                    print("favsoda = \"royal\"")
                    print("is_student = True")
                    print("parcelpayment = 299")
                    print("\nprint(color)")
                    print("print(favsoda)")
                    print("print(is_student)")
                    print("print(parcelpayment)")
                    out()
                    color = "red"
                    favsoda = "royal"
                    is_student = True
                    parcelpayment = 299
                    print(color)
                    print(favsoda)
                    print(is_student)
                    print(parcelpayment)
                    note()
                    print("A variable is created once you insert the variable name, an equal sign (=), and then its value.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()     
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break  
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Variables? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()               

            elif sub == "2.3":
                while True:
                    space()
                    print("/// 2.3 Variable Naming Rules \\\\\\")
                    print("When creating variable names, always remember that:\n")
                    print("\t1. Variable names cannot begin with a number.")
                    print("\t2. Variable names cannot contain spaces.")
                    print("\t3. They can contain letters, numbers, and underscores.")
                    print("\t4. A string variable must always have quotation marks in order to be valid.")
                    print("\n-----------Invalid Examples-----------")
                    print("1color = \"red\"")
                    print("is locked = True")
                    print("time = noon")
                    note()
                    print("These variables would result in an error in the code.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()      
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break  
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Variables? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()          

            elif sub == "2.4":
                while True:
                    space()
                    print("/// 2.4 Reassigning Variables \\\\\\")
                    print("The value in a variable can be changed later on in the program.\n")
                    ex()
                    print("score = 50")
                    print("print(score)")
                    print("score = 65")
                    print("print(score)")
                    out()
                    score = 50
                    print(score)
                    score = 65
                    print(score)
                    note()
                    print("This allows the reassignment of values of variables in the program.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()  
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                    
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Variables? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()          

            elif sub == "2.5":
                while True:
                    space()
                    print("/// 2.5 User Input \\\\\\")
                    print("The input() function allows users to enter information.\n")
                    ex()
                    print("name = input(\"What is your name? \")")
                    print("print(\"Hello,\",name)")
                    out()
                    name = input("What is your name? ")
                    print("Hello,",name)
                    note()
                    print("Take note that the input() function returns a string by default. Use int() or float() when the input() needs a numerical data.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()          
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Variables? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()        

            elif sub == "2.6":
                while True:
                    space()
                    print("/// 2.6 Type Conversion (Type Casting) \\\\\\")
                    print("Type casting changes a value from one data type to another.\n")
                    print("Function\t\t\tConversion")
                    print("int()\t\t\tConverts to integer")
                    print("float()\t\t\tConverts to decimal")
                    print("str()\t\t\tConverts to string")
                    print("bool()\t\t\tConverts to Boolean")
                    ex()
                    print("number = \"14\"")
                    print("print(type(number))")
                    print("number = int(number)")
                    print("print(number + 5)")
                    print("print(type(number))")                    
                    out()
                    number = "14"
                    print(type(number))
                    number = int(number)
                    print(number + 5)
                    print(type(number))
                    note()
                    print("The type() function allows you to see which data type the variable is.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()   
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                   
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Variables? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()          

            elif sub == "0":
                top()
                break

            else:
                elsa()

    elif choice == "3":
        topic = "Operators"
        while True:
            space()
            print("----------------------------------------------")
            print(">>> 3. Operators <<<")
            print("\tOperators are symbols or keywords used to perform operations on variables and values.")
            subtop()
            print("\n    3.1\t Arithmetic Operators")
            print("    3.2\t Comparison Operators")
            print("    3.3\t Assignment Operators")
            print("    3.4\t Logical Operators")
            print("    0\t Back to Navigation Menu\n")
            print("----------------------------------------------")
            sub = input("Which subtopic would you like to explore? ")

            if sub == "3.1":
                while True:
                    space()
                    print("/// 3.1 Arithmetic Operators \\\\\\")
                    print("This is used to perform mathematical calculations.")
                    print("Operator\t\tName\t\tExample\t\tResult")
                    print("+\t\tAddition\t\t10 + 5\t\t15")
                    print("-\t\tSubtraction\t\t10 - 5\t\t5")
                    print("*\t\tMultiplication\t\t10 * 5\t\t50")
                    print("/\t\tDivision\t\t20 / 5\t\t4.0")
                    print("//\t\tFloor Division\t\t21 // 4\t\t5")
                    print("%\t\tModulus\t\t\t13 % 3\t\t1")
                    print("**\t\tExponentiation\t\t4 ** 3\t\t64")
                    ex()
                    print("a = 6")
                    print("b = 4")
                    print("\nprint(a + b)")
                    print("print(a - b)")
                    print("print(a * b)")
                    print("print(a / b)")
                    print("print(a // b)")
                    print("print(a % b)")
                    print("print(a ** b)")
                    out()
                    a = 6
                    b = 4
                    print(a + b)
                    print(a - b)
                    print(a * b)
                    print(a / b)
                    print(a // b)
                    print(a % b)
                    print(a ** b)
                    note()
                    print("/ returns the division result as a float. // returns the result rounded down. % returns the remainder. ** raises a number to a power.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()   
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                   
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Variables? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()   

            elif sub == "3.2":
                while True:
                    space()
                    print("/// 3.2 Comparison Operators \\\\\\")
                    print("This is used to compare two values. The result is always either True or False.")
                    print("Operator\t\tMeaning\t\t\tExample")
                    print("==\t\tEqual to\t\t\t6 == 6")
                    print("!=\t\tNot equal to\t\t\t8 != 4")
                    print(">\t\tGreater than\t\t\t15 > 5")
                    print("<\t\tLess than\t\t\t4 < 7")
                    print(">=\t\tGreater than or equal to\t5 >= 5")
                    print("<=\t\tLess than or equal to\t\t5 <= 9")
                    ex()
                    print("a = 6")
                    print("b = 4")
                    print("\nprint(a == b)")
                    print("print(a != b)")
                    print("print(a > b)")
                    print("print(a < b)")
                    print("print(a >= b)")
                    print("print(a <= b)")
                    out()
                    a = 6
                    b = 4
                    print(a == b)
                    print(a != b)
                    print(a > b)
                    print(a < b)
                    print(a >= b)
                    print(a <= b)
                    note()
                    print("By comparing the values, you will be able to tell if it's True for that comparison when you use these.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Variables? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()                   

            elif sub == "3.3":
                while True:
                    space()
                    print("/// 3.3 Assignment Operators \\\\\\")
                    print("This is used to assign or update the value of a variable.")
                    print("Operator\tExample\t\tEquivalent")
                    print("=\t\tx = 8\t\tAssigns 8")
                    print("+=\t\tx += 4\t\tx = x + 4")
                    print("-=\t\tx -= 4\t\tx = x - 4")
                    print("*=\t\tx *= 4\t\tx = x * 4")
                    print("/=\t\tx /= 4\t\tx = x / 4")
                    print("//=\t\tx //= 4\t\tx = x // 4")
                    print("%=\t\tx %= 4\t\tx = x % 4")
                    print("**=\t\tx **= 4\t\tx = x ** 4")
                    ex()
                    print("x = 7")
                    print("x += 4")
                    print("print(x)")
                    print("x -= 2")
                    print("print(x)")
                    print("x *= 3")
                    print("print(x)")
                    print("x /= 2")
                    print("print(x)")
                    print("x //= 2")
                    print("print(x)")
                    print("x %= 4")
                    print("print(x)")
                    print("x **= 8")
                    print("print(x)")
                    out()
                    x = 7
                    x += 4
                    print(x)
                    x -= 2
                    print(x)
                    x *= 3
                    print(x)
                    x /= 2
                    print(x)
                    x //= 2
                    print(x)
                    x %= 4
                    print(x)
                    x **= 8
                    print(x)
                    note()
                    print("You can use these to calculate within the program.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()  
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                    
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Variables? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()   

            elif sub == "3.4":
                while True:
                    space()
                    print("/// 3.4 Logical Operators \\\\\\")
                    print("This is used to perform mathematical calculations.")
                    print("Operator\t\tMeaning")
                    print("and\t\tTrue if both conditions are true")
                    print("or\t\tTrue if at least one condition is true")
                    print("not\t\tReverses the Boolean result")
                    ex()
                    print("age = 21")
                    print("\nprint(age >= 21 and age <= 30)")
                    print("print(age < 21 or age > 60)")
                    print("print(not(age >= 21))")
                    out()
                    age = 21
                    print(age >= 21 and age <= 30)
                    print(age < 21 or age > 60)
                    print(not(age >= 21))
                    note()
                    print("In the not operator, if the original is True, then it will become False due to being reversed.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()     
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                 
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Variables? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()   

            elif sub == "0":
                top()
                break

            else:
                elsa()
        
    elif choice == "4":
        topic = "Conditionals"
        while True:
            space()
            print("------------------------------------------------")
            print(">>> 4. Conditionals <<<")
            print("\tConditionals are used to allow a program to make decisions based on whether a condition is true or false.")
            subtop()
            print("\n    4.1\t The if Statement")
            print("    4.2\t The if-else Statement")
            print("    4.3\t The if-elif-else Statement")
            print("    4.4\t Nested Conditions")
            print("    4.5\t Combining Conditions")
            print("    0\t Back to Navigation Menu\n")
            print("------------------------------------------------")
            sub = input("Which subtopic would you like to explore? ")

            if sub == "4.1":
                while True:
                    space()
                    print("/// 4.1 The if Statement \\\\\\")
                    print("This is used to execute a block of code only when a condition is true.")
                    syn()
                    print("if condition:")
                    print("\tstatement")
                    ex()
                    print("gwa = 90")
                    print("\nif gwa >= 90:")
                    print("\tprint(\"Congrats, you are an honor student!\")")
                    out()
                    gwa = 90
                    if gwa >= 90:
                        print("Congrats, you are an honor student!")
                    note()
                    print("Since the value meets the condition, making it true, it then displays the message. Always insert a tab space for the statement part for the condition to run.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()   
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                   
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Conditionals? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()   

            elif sub == "4.2":
                while True:
                    space()
                    print("/// 4.2 The if-else Statement \\\\\\")
                    print("This is provides two possible outcomes depending on the condition.")
                    syn()
                    print("if condition:")
                    print("\tstatement")
                    print("else:")
                    print("\tstatement")
                    ex()
                    print("gwa = 87")
                    print("\nif gwa >= 90:")
                    print("\tprint(\"Congrats, you are an honor student!\")")
                    print("else:")
                    print("\tprint(\"Better luck next time.\")")
                    out()
                    gwa = 87
                    if gwa >= 90:
                        print("Congrats, you are an honor student!")
                    else:
                        print("Better luck next time.")
                    note()
                    print("Since the gwa given is below the if condition, its output will be the one under the else statement.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()    
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                  
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Conditionals? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()   

            elif sub == "4.3":
                while True:
                    space()
                    print("/// 4.3 The if-elif-else Statement \\\\\\")
                    print("This is used to provide more than two conditions to check.")
                    syn()
                    print("if condition:")
                    print("\tstatement")
                    print("elif condition:")
                    print("\tstatement")
                    print("else:")
                    print("\tstatement")
                    ex()
                    print("gwa = 85")
                    print("\nif gwa >= 90:")
                    print("\tprint(\"Paldo\")")
                    print("elif gwa >= 85:")
                    print("\tprint(\"Goods na\")")
                    print("elif gwa >= 80:")
                    print("\tprint(\"Pwede na'to\")")
                    print("else:")
                    print("\tprint(\"Aray ko po\")")
                    out()
                    gwa = 85
                    if gwa >= 90:
                        print("Paldo")
                    elif gwa >= 85:
                        print("Goods na")
                    elif gwa >= 80:
                        print("Pwede na'to")
                    else:
                        print("Aray ko po")
                    note()
                    print("The output displayed will be the statement under the elif condition since the value given falls under that condition.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()     
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                 
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Conditionals? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()   

            elif sub == "4.4":
                while True:
                    space()
                    print("/// 4.4 Nested Conditions \\\\\\")
                    print("This is a conditional statement placed inside another conditional statement.")
                    syn()
                    print("if condition:")
                    print("\tif condition:")
                    print("\t\tstatement")
                    print("\telse:")
                    print("\t\tstatement")
                    print("else:")
                    print("\tstatement")
                    ex()
                    print("age = 31")
                    print("has_id = True")
                    print("\nif age >= 18:")
                    print("\tif has_id:")
                    print("\t\tprint(\"You are free to enter.\")")
                    print("\telse:")
                    print("\t\tprint(\"Where's your ID?\")")
                    print("else:")
                    print("\tprint(\"You are not allowed to enter.\")")
                    out()
                    age = 31
                    has_id = True
                    if age >= 18:
                        if has_id:
                            print("You are free to enter.")
                        else:
                            print("Where's your ID?")
                    else:
                        print("You are not allowed to enter.")
                    note()
                    print("Python will check the age first due to it being the first condition. If the age is at least 18, it then checks if they have an ID.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()   
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                   
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Conditionals? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()   

            elif sub == "4.5":
                while True:
                    space()
                    print("/// 4.5 Combining Conditions \\\\\\")
                    print("You can combine multiple conditions with logical operators in one statement.")
                    ex()
                    print("grade = 90")
                    print("attendance = 95")
                    print("\nif grade >= 75 and attendace >= 80:")
                    print("\tprint(\"You passed.\")")
                    print("else:")
                    print("\tprint(\"You failed.\")")
                    out()
                    grade = 90
                    attendance = 95
                    if grade >= 75 and attendance >= 80:
                        print("You passed.")
                    else:
                        print("You failed.")
                    note()
                    print("Both conditions must be met since we used the and operator.\n")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Conditionals? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()   

            elif sub == "0":
                top()
                break

            else:
                elsa()

    elif choice == "5":
        topic = "Loops"
        while True:
            space()
            print("-----------------------------------------")
            print(">>> 5. Loops <<<")
            print("\tLoops are used to repeatedly execute a block of code. They help avoid writing the same statements multiple times.")
            subtop()
            print("\n    5.1\t The for Loop")
            print("    5.2\t Using range()")
            print("    5.3\t The while Loop")
            print("    5.4\t Nested Loops")
            print("    5.5\t The break Statement")
            print("    5.6\t The continue Statement")
            print("    5.7\t The pass Statement")
            print("    0\t Back to Navigation Menu\n")
            print("-----------------------------------------")
            sub = input("Which subtopic would you like to explore? ")

            if sub == "5.1":
                while True:
                    space()
                    print("/// 5.1 The for Loop \\\\\\")
                    print("This is used to repeat over a sequence, such as a list, string, or even a range of numbers.")
                    ex()
                    print("for x in range(7):")
                    print("\tprint(x)")
                    out()
                    for x in range(7):
                        print(x)
                    note()
                    print("The start of the list is always 0 unless you specify it with the range(), making it start at 0 and stop before the given number. Learn more about the range() function in the 5.2 Using range() subtopic.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Loops? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()                   

            elif sub == "5.2":
                while True:
                    space()
                    print("/// 5.2 Using range() \\\\\\")
                    print("The range() function generates a sequence of numbers.\n")
                    print("Syntax\t\t\t\tDescription")
                    print("range(stop)\t\t\tStarts at 0 and stops before the given number")
                    print("range(start, stop)\t\tStarts at a specified number")
                    print("range(start, stop, step)\tSpecifies the starting number, ending limit, and increase")
                    print("\n-----------Example 1-----------")
                    print("for x in range(1, 10):")
                    print("\tprint(x)")
                    print("\n-----------Output 1-----------")
                    for x in range(1, 10):
                        print(x)
                    print("\n-----------Example 2-----------")
                    print("for x in range(2, 11, 2):")
                    print("\tprint(x)")
                    print("\n-----------Output 2-----------")
                    for x in range(2, 11, 2):
                        print(x)
                    note()
                    print("The step value of 2 means the number increases by 2 each time.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                      
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Loops? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()             

            elif sub == "5.3":
                while True:
                    space()
                    print("/// 5.3 The while Loop \\\\\\")
                    print("This is used to repeat a block of code as long as the condition remains true.")
                    ex()
                    print("x = 3")
                    print("while x <= 7:")
                    print("\tprint(x)")
                    print("\tx += 1")
                    out()
                    x = 3
                    while x <= 7:
                        print(x)
                        x += 1
                    note()
                    print("The loop continues until it less than or equal to 7. The x += 1 statement increases the value until the loop eventually stops.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()   
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                   
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Loops? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()      

            elif sub == "5.4":
                while True:
                    space()
                    print("/// 5.4 Nested Loops \\\\\\")
                    print("This is a loop placed inside another loop.")
                    ex()
                    print("for x in range(1,5):")
                    print("\tfor y in range(1,3):")
                    print("\t\tprint(x,y)")
                    out()
                    for x in range(1,5):
                        for y in range(1,3):
                            print(x,y)
                    note()
                    print("The inner loop repeats completely every time the outer loop runs. Since for y in range(1,3) is 1 and 2, it will repeat for each number in the for x range(1,5).")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Loops? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()      

            elif sub == "5.5":
                while True:
                    space()
                    print("/// 5.5 The break Statement \\\\\\")
                    print("This is used to stop a loop immediately, even if its condition is still true.")
                    ex()
                    print("for x in range(3,9):")
                    print("\tif x == 6:")
                    print("\t\tbreak")
                    print("\tprint(x)")
                    out()
                    for x in range(3,9):
                        if x == 6:
                            break
                        print(x)
                    note()
                    print("The loop will run and stop before it hits 6.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Loops? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()      

            elif sub == "5.6":
                while True:
                    space()
                    print("/// 5.6 The continue Statement \\\\\\")
                    print("This is used to skip the current iteration and proceeds to the next one.")
                    ex()
                    print("for x in range(3,9):")
                    print("\tif x == 6:")
                    print("\t\tcontinue")
                    print("\tprint(x)")
                    out()
                    for x in range(3,9):
                        if x == 6:
                            continue
                        print(x)
                    note()    
                    print("The loop will run and skip 6.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()  
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                    
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Loops? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()      

            elif sub == "5.7":
                while True:
                    space()
                    print("/// 5.7 The pass Statement \\\\\\")
                    print("This acts as a placeholder. It does nothing when executed.\n")
                    ex()
                    print("for x in range(8):")
                    print("\tif x == 6:")
                    print("\t\tpass")
                    print("\tprint(x)")
                    out()
                    for x in range(8):
                        if x == 6:
                            pass
                        print(x)
                    note()
                    print("The loop will run as it normally should. You can use the pass statement as a placeholder if you want to run other codes in the program, like leave it for later type of situation.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()   
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                   
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Loops? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()  

            elif sub == "0":
                top()
                break

            else:
                elsa()

    elif choice == "6":
        topic = "Lists"
        while True:
            space()
            print("-----------------------------------------")
            print(">>> 6. Lists <<<")
            print("\tLists are used to store multiple items in a single variable. They are ordered, changeable, and allows duplicate values.")
            subtop()
            print("\n    6.1\t Creating a List")
            print("    6.2\t Accessing List Items (Indexing)")
            print("    6.3\t Changing List Items")
            print("    6.4\t Adding Items to a List")
            print("    6.5\t Removing Items from a List")
            print("    6.6\t Finding the Length of a List")
            print("    6.7\t Sorting Lists")
            print("    6.8\t Looping Through Lists")
            print("    6.9\t Checking if an Item Exists")
            print("    6.10 List Slicing")
            print("    0\t Back to Navigation Menu\n")
            print("-----------------------------------------")
            sub = input("Which subtopic would you like to explore? ")

            if sub == "6.1":
                while True:
                    space()
                    print("/// 6.1 Creating a List \\\\\\")
                    print("This is used to store items in a list. Lists are creating using square brackets [].")
                    ex()
                    print("colors = [\"red\",\"blue\",\"purple\",\"black\"]")
                    print("\nprint(colors)")
                    out()
                    colors = ["red","blue","purple","black"]
                    print(colors)
                    note()
                    print("When printing the list, it'll display all the items in the output.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()     
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                 
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Lists? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()    

            elif sub == "6.2":
                while True:
                    space()
                    print("/// 6.2 Accessing List Items (Indexing) \\\\\\")
                    print("Each item in a list has an index number. In Python, indexing starts at 0.")
                    ex()
                    print("colors = [\"red\",\"blue\",\"purple\",\"black\"]")
                    print("\nprint(colors[0])")
                    print("print(colors[1])")
                    print("print(colors[2])")
                    print("print(colors[3])")
                    print("print(colors[-3])")
                    out()
                    colors = ["red","blue","purple","black"]
                    print(colors[0])
                    print(colors[1])
                    print(colors[2])
                    print(colors[3])
                    print(colors[-3])
                    note()
                    print("Notice how red is [0]? The list always starts at 0, not 1. The negative index is where the program counts from the end first hence why blue is displayed for [-3].")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()          
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                            
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Lists? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()    

            elif sub == "6.3":
                while True:
                    space()
                    print("/// 6.3 Changing List Items \\\\\\")
                    print("It is possible to assign a new value to an item in a list.")
                    ex()
                    print("colors = [\"red\",\"blue\",\"purple\",\"black\"]")
                    print("\ncolors[1] = \"white\"")
                    print("\nprint(colors)")
                    out()
                    colors = ["red","blue","purple","black"]
                    colors[1] = "white"
                    print(colors)
                    note()
                    print("Think of this as an overwrite function in a list.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Lists? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()    

            elif sub == "6.4":
                while True:
                    space()
                    print("/// 6.4 Adding Items to a List \\\\\\")
                    print("There are different methods for adding items.\n")
                    print("Method\t\tPurpose")
                    print("append()\tAdds an item at the end")
                    print("insert()\tAdds an item at a specific index")
                    ex()
                    print("colors = [\"red\",\"blue\",\"purple\",\"black\"]")
                    print("\ncolors.append(\"pink\")")
                    print("fruits.insert(1, \"white\")")
                    print("\nprint(colors)")
                    out()
                    colors = ["red","blue","purple","black"]
                    colors.append("pink")
                    colors.insert(1, "white")
                    print(colors)
                    note()
                    print("Remember that append() only adds at the end of a list while insert() is specific positioning.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Lists? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()    

            elif sub == "6.5":
                while True:
                    space()
                    print("/// 6.5 Removing Items from a List \\\\\\")
                    print("These are the method for removing items from a list.\n")
                    print("Method\t\t\tPurpose")
                    print("remove()\t\tRemoves a specific value")
                    print("pop()\t\t\tRemoves an item using its index or it removes the last item if no index is given")
                    ex()
                    print("colors = [\"red\",\"blue\",\"purple\",\"black\"]")
                    print("\ncolors.remove(\"black\")")
                    print("\nprint(colors)")
                    print("\ncolors.pop()")
                    print("\nprint(colors)")
                    out()
                    colors = ["red","blue","purple","black"]
                    colors.remove("black")
                    print(colors)
                    colors.pop()
                    print(colors)
                    note()
                    print("When printing the list, it'll display all the items in the output.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()  
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                    
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Lists? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()    

            elif sub == "6.6":
                while True:
                    space()
                    print("/// 6.6 Finding the Length of a List \\\\\\")
                    print("The len() function returns the number of items in a list.")
                    ex()
                    print("colors = [\"red\",\"blue\",\"purple\",\"black\"]")
                    print("\nprint(len(colors))")
                    out()
                    colors = ["red","blue","purple","black"]
                    print(len(colors))
                    note()
                    print("The len() function just counts your items that is in the list.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Lists? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()    

            elif sub == "6.7":
                while True:
                    space()
                    print("/// 6.7 Sorting Lists \\\\\\")
                    print("The sort() method arranged list items in ascending or descending order.")
                    ex()
                    print("numbers = [6,3,7,2,9]")
                    print("\nnumbers.sort()")
                    print("\nprint(numbers)")
                    print("\nnumbers.sort(reverse=True)")
                    print("\nprint(numbers)")
                    out()
                    numbers = [6,3,7,2,9]
                    numbers.sort()
                    print(numbers)
                    numbers.sort(reverse=True)
                    print(numbers)
                    note()
                    print("sort() is ascending and sort(reverse=True) is descending.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Lists? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()    

            elif sub == "6.8":
                while True:
                    space()
                    print("/// 6.8 Looping Through Lists \\\\\\")
                    print("In order to access every item in a list, you can use a for loop.")
                    ex()
                    print("colors = [\"red\",\"blue\",\"purple\",\"black\"]")
                    print("\nfor color in colors:")
                    print("\tprint(color)")
                    out()
                    colors = ["red","blue","purple","black"]
                    for color in colors:
                        print(color)
                    note()
                    print("The loop prints each item one at a time.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Lists? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()    

            elif sub == "6.9":
                while True:
                    space()
                    print("/// 6.9 Checking if an Item Exists \\\\\\")
                    print("Use in to determine whether an item is present in a list.")
                    ex()
                    print("colors = [\"red\",\"blue\",\"purple\",\"black\",\"pink\",\"orange\",\"violet\",\"green\"]")
                    print("\nif \"pink\" in colors:")
                    print("\tprint(\"Pink is in the list.\")")
                    out()
                    colors = ["red","blue","purple","black","pink","orange","violet","green"]
                    if "pink" in colors:
                        print("Pink is in the list.")
                    note()
                    print("This just confirms whether an item is actually in a list if there are way too many items to keep track of.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()    
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                  
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Lists? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()    

            elif sub == "6.10":
                while True:
                    space()
                    print("/// 6.10 List Slicing \\\\\\")
                    print("This allows you to print a specific portion of a list.")
                    syn()
                    print("list[start:end]")
                    ex()
                    print("colors = [\"red\",\"blue\",\"purple\",\"black\",\"pink\",\"orange\",\"yellow\"]")
                    print("\nprint(colors[1:4])")
                    out()
                    colors = ["red","blue","purple","black","pink","orange","yellow"]
                    print(colors[1:4])
                    note()
                    print("The ending index is excluded hence why there's only 3 colors.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()  
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                    
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Lists? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print() 

            elif sub == "0":
                top()                
                break

            else:
                elsa()

    elif choice == "7":
        while True:
            topic = "Functions"
            space()
            print("---------------------------------------------")
            print(">>> 7. Functions <<<")
            print("\tLists are used to store multiple items in a single variable. They are ordered, changeable, and allows duplicate values.")
            subtop()
            print("\n    7.1\t Defining and Executing a Function")
            print("    7.2\t Functions with Parameters")
            print("    7.3\t Functions with Multiple Parameters")
            print("    7.4\t Default Parameters")
            print("    0\t Back to Navigation Menu\n")
            print("---------------------------------------------")
            sub = input("Which subtopic would you like to explore? ")

            if sub == "7.1":
                while True:
                    space()
                    print("/// 7.1 Defining and Executing a Function \\\\\\")
                    print("The def keyword is used to name a statement and reuse it throughout the program without rewriting its code.")
                    syn()
                    print("def function_name():")
                    print("\tstatement")
                    ex()
                    print("def greet():")
                    print("\tprint(\"Hi there, welcome to my Python Navigation Menu!\")")
                    print("\ngreet()")
                    print("greet()")
                    out()
                    def greet():
                        print("Hi there, welcome to my Python Navigation Menu!")
                    greet()
                    greet()
                    note()
                    print("We defined greet() to execute that text every time it is written.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe() 
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                     
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Functions? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()    

            elif sub == "7.2":
                while True:
                    space()
                    print("/// 7.2 Functions with Parameters \\\\\\")
                    print("Parameters are variables placed inside the parentheses when defining a function. They allow functions to receive information.")
                    ex()
                    print("def greet(name):")
                    print("\tprint(\"Hi there,\",name)")
                    print("\ngreet(\"Munin\")")
                    out()
                    def greet(name):
                        print("Hi there,",name)
                    greet("Munin")
                    note()
                    print("The name is the parameter, while \"Munin\" is the argument passed to the function. The \"Munin\" is the name inside greet(name).")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()   
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                   
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Functions? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()    

            elif sub == "7.3":
                while True:
                    space()
                    print("/// 7.3 Functions with Multiple Parameters \\\\\\")
                    print("This is where we can make a function accept more than one parameter")
                    ex()
                    print("def minus(a,b):")
                    print("\tprint(a-b)")
                    print("\nminus(20,5)")
                    out()
                    def minus(a,b):
                        print(a-b)
                    minus(20,5)
                    note()
                    print("The function receives two values, this being 20 and 5, and subtracts 5 from 20. 20 being the a and 5 being the b.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                      
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Functions? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()  

            elif sub == "7.4":
                while True:
                    space()
                    print("/// 7.4 Default Parameters \\\\\\")
                    print("The default value will be used if no value is provided.")
                    ex()
                    print("def greet(name=\"Detective\"):")
                    print("\tprint(\"Hi there,\",name)")
                    print("\ngreet(\"Munin\")")
                    print("greet()")
                    out()
                    def greet(name="Detective"):
                        print("Hi there,",name)
                    greet("Munin")
                    greet()
                    note()
                    print("When no value is given to the function, the default value will be used. The default value in the example is Detective.")
                    line()
                    trial = input("Would you like to try coding? ")
                    while True:
                        if trial.lower() == "yes":
                            print("\n")
                            print("Enter a line of code (press the 'Enter button' to finish):")
                            code = []
                            cod()
                            exe()  
                            line()
                            reco = input("Would you like to keep coding? ")
                            if reco == "yes":
                                continue
                            else:
                                break                                    
                        else:
                            break
                    line()                                     
                    back = input("Would you like to go back to the Subtopic Menu of Functions? ")
                    if back.lower() == "yes":
                        break
                    else:
                        print()  

            elif sub == "0":
                top()
                break

            else:
                elsa()

    elif choice == "8":
        while True:
            space()
            print("Enter a line of code (press the 'Enter button' to finish):")
            code = []
            cod()
            exe()   
            line()
            print("    1\t Back to Main Menu")
            print("    2\t Keep Coding")
            babalik = input("Which number will you pick? ")
            if babalik == "1":
                break
            elif babalik == "2":
                continue
            else:
                print("Choice not available.")

    elif choice == "0":
        print("Thank you for visiting the Python Navigation Menu!")
        break

    else:
        print("That topic is not available.")

#Easter egg: Len is my online name/nickname
#I made it like this to teach my friend who was supposed to be IT; easy to see and kinda simple to understand