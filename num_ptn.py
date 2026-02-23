N=6
size=(2*N)+3 
center=size//2

for i in range(size):
    for j in range(size):
        
        if i==0 or i==size-1 or j==0 or j==size-1:
            print("0",end=" ")
            
        elif i==center and j==center:
            print("0",end=" ")

        elif i==center or j==center:
            print(" ",end=" ")
            
        else:
            if i<center and j<center:
                if j>=i:
                    print(center-j,end=" ")
                else:
                    print(" ",end=" ")
            
            elif i<center and j>center:
                val=size-1-j
                if val<=i:
                    print(val,end=" ")
                else:
                    print(" ",end=" ")

            elif i>center and j<center:
                limit=size-1-i
                if j<=limit:
                    print(j,end=" ")
                else:
                    print(" ",end=" ")
            
            elif i>center and j>center:
                val=j-center
                row_val=i-center
                if val<=row_val:
                    print(val,end=" ")
                else:
                    print(" ",end=" ")
    print() 