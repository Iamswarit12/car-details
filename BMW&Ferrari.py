class BMW: #BWM class #Polymorphism homework
    
    def fuel_type(self):
        print("\nThe fuel type of the BMW M8 is = 'premium unleaded gasoline' ")

    def max_speed(self):
        print("The max speed of the BMW M8 is = '250 kph ")

class Ferrari: # Ferrari class

    def fuel_type(self):
        print("\nThe fuel type of the Ferrari Laferrari is = 'petrol/hybrid' ")

    def max_speed(self):
        print("The max speed of the Ferrari Laferrari is = '350 kph' \n")

object_bmw = BMW()
object_ferrari = Ferrari()

for car_details in (object_bmw, object_ferrari):
    car_details.fuel_type()
    car_details.max_speed()

print(" BMW M8    &")
print(" Ferrari Laferrari \n")