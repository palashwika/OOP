class dog:
    #Class attribute
    animal="Canidae"
    
    #Instance attribute
    def __init__(self,breed,color):
        self.breed=breed
        self.color=color

#Objects
Lily=dog("German Shepherd", "black")
Phoebe=dog("Pomeranian","white")

print("Lily is part of the {} family, is a {} and is the color {}".format(Lily.animal,Lily.breed,Lily.color))
print("Phoebe is part of the {} family, is a {} and is the color {}".format(Phoebe.animal,Phoebe.breed,Phoebe.color))
