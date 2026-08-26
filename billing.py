print("============================")
print("        SHOPPING BILL       ")
print("============================")

customer=input("enter the name:")

#product 1
product_1=input("\nEnter name of product1:")
price_1=float(input("Enter product1 price:"))
quantity_1=int(input("enter quantity of product1:"))

#product 2
product_2=input("enter name of product2:")
price_2=float(input("enter product2 price:"))
quantity_2=int(input("enter quantity of product2:"))

#product 3
product_3=input("enter name of product3:")
price_3=float(input("enter product3 price:"))
quantity_3=int(input("enter quantity of product3:"))

#individual total of products
total_1=price_1*quantity_1
total_2=price_2*quantity_2
total_3=price_3*quantity_3

#calculate subtotal
subtotal= total_1+ total_2 + total_3

#GST
gst=subtotal*0.18

#Finnal amount
Finnalamount=subtotal+gst

#print bill
print("\n========================")
print("         FINNAL BILL      ")
print("==========================")

print("customer:",customer)

print("------------------------------------")
print("PRODUCT      QTY     PRICE     TOTAL")
print("------------------------------------")

print(f"{product_1: <13} {quantity_1:<7}  ₹{price_1: <7.2f}  ₹{total_1:.2f}")
print(f"{product_2: <13} {quantity_1:<7}  ₹{price_2: <7.2f}  ₹{total_2:.2f}")
print(f"{product_3: <13} {quantity_1:<7}  ₹{price_3: <7.2f}  ₹{total_3:.2f}")

print("-----------------------------------")
print(f"Subtotal:                 ₹{subtotal:.2f}")
print(f"GST (18%):                ₹{gst:.2f}")
print("-----------------------------------")
print(f"FINAL AMOUNT:             ₹{Finnalamount:.2f}")
print("===================================")
print("       Thank You! Visit Again")
print("===================================")