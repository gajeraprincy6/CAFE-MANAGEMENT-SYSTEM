#cafe management system
price = {
    "meggie":50,
    "pizza":80,
    "rice":30,
    "cold drink":20,
}
#GREET
print("WELCOME TO OUR CAFE");
print("Meggie : RS50\n,Pizza : RS80\n,Rice : 30\n,cold drink : 20")
order_total = 0
firstitem = input("Enter your first item:")
if firstitem in price:
    order_total += price[firstitem] #0+50
    print("your Order has been added:",firstitem)
else:
    print("your item is not available:",firstitem)
seconditem = input("ENTER your second item:")
if seconditem in price:
    order_total += price[seconditem]
    print("your second item is add:",seconditem)
else:
    print("your item is not available:",seconditem)
print("TOTAL AMOUNT IS:",order_total)

