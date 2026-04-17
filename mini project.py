veg=['pototo','tomoto','onion','carrot','drumstik']
qunt=[10,25,30,23,56]
price=[30,45,19,33,40]
veg_cart=[]
qnt_cart=[]
price_cart=[]
while True:
   
    item=input('what you want sir/mem:')
    if item=='done' or item=='':
       
        print(''*10,'item',''*10,'quantity',''*10,'amount')
        for a,b,c, in zip(veg_cart,qnt_cart,price_cart):
            print(a,''*10,b,''*10,c,''*10)
        print('---'*2)
        print('total_amount:',sum(price_cart))
        bill=input('card or cash sir/mem: ')
        if bill=='card' or bill=='cash':
            print("pay sir/mem")
        else:
            print("upi")
            break
        
         
    if item in veg:
            qnt= float(input("how much quantity you want: "))
            idx= veg.index(item)
            if qnt<=qunt[idx]:
              price_per=price[idx]
              amount=price[idx]*qnt
              veg_cart.append(item)
              qnt_cart.append(qnt)
              price_cart.append(amount)

            else:
              print("out of stock SORRY")
    else:
        print(item, 'is not available')
            
            
    
