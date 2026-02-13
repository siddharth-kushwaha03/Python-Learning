
# f=open("demo.txt", "r")
# f.write("i want to learn python")

# f.close() 

# with open ("practice.text","w")as f:
#     f.write ("hi every one\nI like programing injava.")
#     f.write("using Java.\nI like programing in java.")

with open("practice.txt," "r")as f:
    data=f.read()
    print(data)
    num=""
    for i in range(len(data)):
        if(data[i]==","):
            print(num)
            nu=""
        else:
            num+= data[i]    