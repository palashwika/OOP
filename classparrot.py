class parrot:
    #class attribute
    species="bird"

    #instance attribute
    def __init__(self,name,age):
        self.name=name
        self.age=age

#instantiate the Parrot Class; Not variables, they are objects
blue=parrot("Blu" ,10)
woo=parrot("woo", 15)

#access the class attributes
print("Blu is a {}".format(blue.species)) #format - fetches the joined information of the class and instance variable
print("Woo is a {}".format(woo.species))

#aqccess instance attributes
print("{} is {} years old".format(blue.name,blue.age))
print("{} is {} years old".format(woo.name,woo.age))