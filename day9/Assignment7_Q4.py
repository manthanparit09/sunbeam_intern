#Q4.
#Given a list of prices, use map() to increase each price by 10%

def price_inc():
 og_price = [1,2,3,4,5,6,7,8,9,100]
 inc_price= lambda n : n+(n*0.10)
 cube_list = list(map(inc_price,og_price))
 print(f"The original price= {og_price}")
 print(f"The price after 10% increase= {cube_list}")
price_inc()