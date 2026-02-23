#     *
#    * *
#   *   *
#  *     *
# *********

n=5
for i in range(1,n+1):
    print(" "*(n-i),end="")
    print("*",end="")
    if i>1 and i<n:
        print(" "*(2*i-3),end="*")
    if i==n:
        print("*"*(i+3),end=" ") 
    print()
    
