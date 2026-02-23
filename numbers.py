a = 6
b = 1
c = 13
n=15
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or i==n or j==1 or j==n or (j==8 and i==8)):
            print("0",end=" ")

        elif(i<8):
            if(j<8):
                if(a>0 and j>b):
                    print(a,end=" ")
                else:
                    print(" ",end=" ")
                a-=1
            elif(j==8):
                a=6
                print(" ",end=" ")
            elif(j>8):
                if(a>0 and j>c):
                    print(a,end=" ")
                else:
                    print(" ",end=" ")
                a-= 1
            else:
                print(" ",end=" ")

        elif (i>8):
            if(j<8):
                if(j<=b):
                    print(a,end=" ")
                else:
                    print(" ",end=" ")  
                a+= 1
            elif(j==8):
                a = 1
                print(" ",end=" ")
            else:
                if(j>c):
                    print(" ",end=" ")
                else:
                    print(a,end=" ")
                a+=1
        else:
            print(" ",end=" ")
    print()
    if(i>=2 and i<8):
        a=6
        b+=1
        c-=1
    elif(i==8):
        b=7
        c=9
        a=1
    elif(i>8):
        a=1
        b-=1
        c+=1