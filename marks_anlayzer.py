marks=[]
n=int(input("Enter the number of subjects:"))
for i in range(n):  
    m=int(input(f"Enter marks for the subject {i+1} :"))
    marks.append(m)
total=sum(marks)
average=total/n
highest=max(marks)
lowest=min(marks)
print("Total:", total)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)