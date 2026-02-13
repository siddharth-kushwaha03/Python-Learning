              #list ques
      
# ques1- create a list of five number and print first and lat element
# a=[1,2,3,4,5,6,9]
# print(a[0])
# print(a[-1])

# ques no 2 - find th sum of all element 

# a=[2,4,5,6,7,8,9]
# print(sum(a))

# ques no.3 count how many times a number appera in a list

# a=[1,2,3,4,5,8,7,8,8,5]
# print(a.count(8))

# ques4- reverse a list without usinhg reverse function 

# num=[2,3,4,5,6,7,8]
# print(num[::-1])

#ques 5 find the maximum and minum number 

# num=[1,3,5,7,9,10,15]
# print(max(num))
# print(min(num))


# ques 6 wap to take a 5 inputs from user and store them in a list

# num = []
# for i in range(5):
#     n=int(input("enter a number: "))
#     num.append(n)
# print(num)


#ques 7 remove duplicate form a llist 

# num=[2,4,6,5,7,7,8,5]
# unique=list(set(num))
# print(unique) 
 

# ques.8- check a given element exicts in a list or not

# num=[10,20,50,70]
# x=20
# if x in num:
#     print("found")
# else:
#     print("not found")    

# ques 9-  sort a list ascending order without using sort

# nums=[2,41,23,4,5,67]
# for i in range (len(nums)):
#     for j in range(i+1,len(nums)):
#         if nums [i]>nums[j]:
#             nums[i],nums[j]=nums[j],nums[i]
#             print(nums)

# using sort 
# nums=[5,4,22,67,9]
# nums.sort()
# print(nums)


# ques -10 multyply all number a list 

# nums=[10,30,20,65]
# result=1
# for n in nums:
#     result*=n
#     print(result)


# ques 11 remove the second element from a list

# a=[10,2,30,40]
# a.remove(2)
# print(a)  
        


#ques 12 count how many times a number appera i a list

# a=[2,3,4,2,3,2,5,67,2,7,2,8,2,7,1,2]
# print(a.count(2))


# ques 13 crate a list and find square

# list=[1,3,5,6,7,9]
# square=[x**2 for x in list]
# print(square)


# ques 14 merge two list into one 

# a=[1,2,3,4]
# b=[2,5,8,9,88]
# sum=(a+b)
# print(sum)


#Ques 15 print any number from a list

# a=[3,4,9,6,7,26.40,20]
# for i in a:
#     if i%2==0:
#         print(i)


# ques 16 print the llongest string

# word=["watermelon","mango","banana","grapes"]
# longest=""
# for w in word:
#     if len(w)> len(longest):
#       longest=w
# print("longest word:",longest)




              # start for tuple ques 

#ques 1 create a tuple 4 cities on and print it

# city=("Agra","Mumbai","Delhi","Luckhnow")
# print(city)


#ques2 find the length of tuple 

# city=("mumbai","agra","delhi","lucknow")
# print(len(city))


#Ques 3- create a tuple print first and last number

# t=(10,20,30,40,50,60)
# print(t[0],t[-1])

#  ques 4-given a tuple check any on eelement present in it or not

# t=("mango","banana","grapes","orange")
# print("mango" in t)
#   or 
    
# t=("mango","banana","grapes","orange")
# if "mango" in t:
#     print("yes")
# else:
#     print("no")

#  ques 5-convert a tuple into a list and one add more number

# t=(1,2,3,4,5)
# lst=list(t)
# lst.append(7)
# print(lst)


# ques-7 swap a two tuples without using a temproary variable

# t1=(1,2,3,4,5)
# t2=(6,7,8,9)
# t1,t2=t2,t1
# print(t1)
# print(t2)

#ques -8 what will be the ouutput 
# t=(1,[2,3],4)
# t[1].append(5)
# print(t)


# ques-9 create a tuple with only one element and check its type ex-(10,) vs (10)

# t1=(10,)
# t2=(10)
# print(type(t1))
# print(type(t2))