start=int(input("Enter starting num"))
end=int(input("Enter ending num"))
for num in range(start,end+1):
    print("Multiplication table of ",num)
    for i in range(1,11):
        print(num,"x",i,"=",num*i)