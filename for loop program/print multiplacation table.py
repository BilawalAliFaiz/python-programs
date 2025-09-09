num=int(input("Enter the number for table:"))
start=int(input("Enter the stating number for table : "))
end=int(input("Enter the ending number for table :"))

for i in range(start,end+1):
    print(num,"x",i,"=",num*i)