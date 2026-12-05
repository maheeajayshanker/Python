num1=[1,2,3,4,5,6]
num2=[6,5,4,3,2,1]
result=[]
for i,j in zip(num1,num2):
    result.append(i+j)
print(result)
