# 1

# def matricha():
#     choose=int(input("enter number"))
#     arr=[]
#     for i in range(1,choose+1):
#         arr2=[]
#         for j in range(1,choose+1):
#             arr2.append(i*j)
#         arr.append(arr2)
#     return arr
# print(matricha())


# 2
# def triangle():
#     choose = int(input("enter number"))
#     for i in range(1,choose+1):
#         print("")
#         for j in range(1,i+1):
#             print(j,end=" ")
# triangle()

# 3
# def stars_tringle():
#     choose = int(input("enter number"))
#     for i in range(1,choose+1):
#         print("*"*i)
# stars_tringle()


# 4

# def match_matrix():
#     choose=int(input("enter number"))
#     for i in range(1,choose+1):
#         flag=True
#         print("")
#         for j in range(1,choose+1):
#             if i==j:
#                 if flag:
#                     print("1",end="")
#                     flag=False
#                 else:
#                     print("0",end="")
#             else:
#                 print("0",end="")
    
# match_matrix()

# 5


# def stars_tringle():
#     choose = int(input("enter number"))
#     for i in range(choose,0,-1):
#         print("*"*i)
# stars_tringle()


# 6

# def matricha():
#     choose=int(input("enter number"))
#     arr=[]
#     scum=0
#     for i in range(1,choose+1):
#         arr2=[]
#         for j in range(1,choose+1):
#             arr2.append(i*j)
#             scum+=i*j
#         arr.append(arr2)
#     print( arr, scum)
# matricha()