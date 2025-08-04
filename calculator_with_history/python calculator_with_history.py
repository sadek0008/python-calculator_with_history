history_file = "history.txt"

def show_history():
    file = open(history_file,"r")
    line = file.read()
    if len(line)==0:
        print("No history found")
    else:
        for lines in reversed(line):
            print(lines.strip())
    file.close()
def clear_history():
    file=open(history_file,"w")
    file.close()
    print("history clearned")
def save_history(equation,result):
    file=open(history_file,"a") #append operation
    file.write(equation + "=" + str(result) + "\n")
    file.close()
def calculation(user_input):
    parts=user_input.split()
    if len(parts) != 3:
        print("invalid operation")
        return
    char1=float(parts[0])
    op =  parts[1]
    char2=float(parts[2])

    
    if op=="+":
        result=char1+char2
    elif op=="-":
        result=char1-char2
    
    elif op=="*":
        result=char1*char2
    
    elif op=="/":
        if char2==0:
         print("Cannot divide by 0") 
         return
        result=char1/char2
    else:
        print("invalid operation")
    if int(result)==result:
        result=int(result)
    print(result)
    save_history(user_input,result)
def main():
    print("this is a simple calculator")
    while True:
        user_input=input("Enter the equation or operation (history,clear-history,exit)")
        if user_input == "history":
            show_history()
        elif user_input=="clear-history":
            clear_history()
        elif user_input=="exit":
            print("Good bye")
            break
        else:
         calculation(user_input)
main()




