x = int(input("enter rows:"))
y = int(input("enter columns:"))
result = []
for k in range(x):
    row=[]
    for l in range(y):
        row.append(k*l)
    result.append(row)
print("Result", result)    
  