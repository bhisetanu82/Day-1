3 #WAP to accept phy ,chem,maths sub marks calculate total and percventage  and if percentage is greater tha equal to 60 and gender is equal to male so he is eligible for placement else eligible for data entrey job
phy=int(input("Enter the Physics:"))
chem=int(input("Enter the Chemistry:"))
math=int(input("Enter the Maths:"))
total = phy + chem + math
percentage = total/3.0  # 3 subjects × 100 marks each
gender=input("Enter the gender like M/F:")

#print("Total =", total)
#print("Percentage =", percentage)

if percentage >= 60 and gender =="M":
    print("Eligible for Placement")
else:
    print("Not eligible for placement")
    
