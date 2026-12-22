#5. Create a set of fruits. Add three new fruits and remove two existing fruits. 


def fruits_set():

 fruit={"mango","guava","papaya","lemon"}
 print(f"fruits list in set : {fruit}")

 fruit.add("Apple")
 print("After Adding Apple: ")
 print(f"fruit{fruit}")
 fruit.add("jamun")
 print("After Adding jamun: ")
 print(f"fruit{fruit}")
 fruit.add("custerdapple")
 print("After Adding custerdapple: ")
 print(f"fruit{fruit}")


 fruit.remove("lemon")
 print("After Removing lemon : ")
 print("fruit",fruit)
 fruit.remove("Apple")
 print("After Removing Apple : ")
 print("fruit",fruit)
fruits_set()