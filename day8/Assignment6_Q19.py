#Q19.
#Create a class Player with name.
#Create a class Team that contains multiple players.
#Add a method to display team members.





class player:
    def __init__(self,name:str):
        self.name=name

class Team:
    def __init__(self,players):
        self.players=players
    def display(self):
        for p in self.players:
            print("The Name of player: ",p.name)

p1 = player("Manthan")
p2 = player("Kartik")
p3 = player("Mira")
p4 = player("Manasi")
p5 = player("Ram")
p6 = player("Mayur") 
p7 = player("Krishna")
p7 = player("Rukmini")
p8 = player("Sita")
p9 = player("Kabir")
p10= player("Ojas")
p11 =player("Rohit")  



players = [p1,p2,p3,p4,p5,p6,p7,p8,p9,p10]
c1=Team(players)
c1.display()


