n=15
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or i==n ):
            print("0 ",end="")
        elif( j==1 or j==n):
            print("0",end=" ")
    print()
print()

n=6
for i in range(n,0,-1):
    print("  "*(n-i),end="")
    for j in range(1,i+1):
        print(i,end=" ")
        i-=1
    i=n-j+1
    print("  "*(n-i+1),end="")
    for j in range(i,0,-1):
        print(j,end=" ")
    print()

n=6
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print("  "*(7-i),end="")
    i=n+1-i
    for j in range(1,i+1):
        print(j,end=" ")
    print("  "*(n-i),end="")
    print()


# n=15
# for i in range(1):
#     for j in range(i,n):
#         print("0 ",end="")
#     print()


# n=6
# for i in range(n,0,-1):
#     print(0,end=" ")
#     print("  "*(n-i),end="")
#     for j in range(1,i+1):
#         print(i,end=" ")
#         i-=1
#     i=n-j+1
#     print("  "*(n-i+1),end="")
#     for j in range(i,0,-1):
#         print(j,end=" ")
#     print(0)

# for i in range(1):
#     print("0",end="")
#     print("  "*(n-i),"0",end="")
#     print("  "*(n-i),"0",end="")
#     print()     

# for i in range(n,0,-1):
#     print(0,end=" ")
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print("  "*(7-i),end="")
#     i=n+1-i
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print("  "*(n-i),end="")
#     print("0")

# n=15
# for i in range(1):
#     for j in range(i,n):
#         print("0 ",end="")
#     print()