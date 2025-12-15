def add(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2
def multi(n1,n2):
    return n1*n2
def div(n1,n2):
    return n1/n2
cal_dic = {"+":add,"-":sub,"*":multi,"/":div}
def calculation():
    num1 = int(input("enter the first number:"))
    
    for symbole in cal_dic:
        print(symbole)
        
    sym = input("enter the the symbole:")
    num2 = int(input("enter the number:"))
    answer = cal_dic[sym](num1,num2)
    print(answer)
    choice = input("enter contimue 'y'and enter second 'n'")
    if(choice == "y"):
        num1 = answer
    else:
        print("\n"*20)
        calculation()

calculation()
    
