#recursive function 
# def show(n):
#     if(n==0):
#         return
#     print(n)
#     show(n-1)
# show(5)

# recursion

# def fact(n):
#     if(n==1 or n==0):
#         return 1
#     return fact(n-1)*n
# print(fact(5))      

# question 1 for recursion 

# def calc_sum(n):
#     if(n== 0):
#         return 0
#     return calc_sum(n-1)+n
# sum = calc_sum(255)
# print(sum)

# ques 2
def print_list(list,idx=0):
    if(idx==len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)

fruits=["lichi","mango","banana","apple"]
print_list(fruits)

 
