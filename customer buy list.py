#this programme will tell you what iten a customer baught from just the name(5 customers)
customer_list = {}
for i in range (1,6):
    a = input("enter customer name : ")
    b = input ("baught item : ")
    customer_list[a] = b

q = input ("enter the name : ")

print(f"this customer baught a  : ",customer_list[q])