class Vehicle:

    def __init__(self,capacity):
        self.capacity=capacity
    
    def fare(self):
        return self.capacity*100

class Bus(Vehicle):

    def fare(self):
        basefare=super().fare()
        maintance_charge=basefare*0.10
        total_fare=basefare+maintance_charge
        return total_fare
bus=Bus(50)
print('The toal fare is:',bus.fare())