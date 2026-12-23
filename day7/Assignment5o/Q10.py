#Q10.Given a list of prices, use map()to apply a 10% discount to each price.


def price_dis():
    price=[100,200,300,400,500,600,700,800,900]
    discount=lambda n:n*0.90
    discount_list=list(map(discount,price))
    print("The Original price: ",price)
    print("The Price after Discount: ",discount_list)
price_dis()