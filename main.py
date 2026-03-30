print("=====CALCULATOR=====")
while(1):
    print("1.ADD")
    print("2.SUBTRACT")
    print("3.MULTIPLY")
    print("4.DIVIDE")
    print("5.EXIT")
    choice=input("Enter your choice:")
    if(choice=="5"):
        print("Exiting from Calculator....")
        break
    else:
     a=int(input("Enter first number:"))
     b=int(input("Enter second number:"))
    if(choice=="1"):
        print("Result:"+str(a+b))
    else:
        if(choice=="2"):
            print("Result:"+str(a-b))
        else:
            if(choice=="3"):
                print("Result:"+str(a*b))
            else:
                if(choice=="4"):
                    if(b!=0):
                        print("Result:"+str(a/b))
                    else:
                        print("Cannot Divide By Zero!!")
                else:
                    if(choice>5):
                        print("Invalid choice!Please try again")

                 
              

                    
                    
                        

                        
                    
                 

       
       
        
   