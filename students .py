n=int(input("enter the value of n\n"))
S=0
H=0
L=100
Name=input("Enter the name\n")
for i in range(n):
     Mark=int(input(f"enter subject {i+1} mark:\n",))
     
     S=S+Mark
     if(Mark>H):
     	H=Mark
     if(L>Mark):
     	L=Mark
A=S/n
print("Name\n",Name)
print("Total\n",S)
print("Highest",H)
print("Lower",L)
print("Average mark")
print(round(A,2))