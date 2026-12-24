#Q9.Create a class Counter with a value starting at 0. Add methods to:
#increment
#decrement
#display value



class Counter:
    def __init__(self):
       # value=0
        self.val=0
    
    def increment(self):
        self.val +=1
        print("After increment: ",self.val)
    def decrement(self):
        self.val-=1
        print("After decrement: ",self.val)
    def display(self):
        
        print("The Initial Value: ",self.val)
a1=Counter()
a1.display()
a1.increment()
a1.display()
a1.decrement()
a1.display()




        
        