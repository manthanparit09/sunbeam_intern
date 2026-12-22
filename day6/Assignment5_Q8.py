#8. Tuple Creation 
# - Create a tuple containing 10 numbers. 
# - Display the first and last elements. 
# - Display the tuple in reverse order. 
# - Find its length.

def tuple_function():
 tp1 = (10,20,30,40,50,60,70,80,90,100)
 print(f"tp1 = {tp1}, type = {type(tp1)}")

 v1,*v2,v3=tp1

 print(f"v1 = {v1}, v3= {v3}")
 tp2=()
 for i in tp1:
    tp2=(i,)+tp1
 print("the tuple in reverse order: ",tp2)
 print(f"lenght of tuple: {len(tp1)}")
tuple_function()



