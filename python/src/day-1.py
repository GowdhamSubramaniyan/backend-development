customer_name=input("enter your name").title()
customer_email=input("enter your email").endswith("@gmail.com")
product_name=input("enter rthe product name").title()
product_price=int(input("enter the product price"))
quantity=int(input("enter the quantity"))
total_price=product_price*quantity
order_above_100=total_price>100

print(f'''
========================================
          ONLINE SHOPPING BILL
========================================

Customer Name    : {customer_name}
Customer Email   : {customer_email}

Product Name     : {product_name}
Product Price    : £{product_price}
Quantity         : {quantity}

Original Total   : £{total_price}
Premium Member   : True
Discount         : £10.00
Final Total      : £{total_price - 10.00}

Order Above £100 : {order_above_100}

========================================
             THANK YOU!
========================================''')






                                                  
