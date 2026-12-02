
import copy

# Classes

class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def GetFullAddress(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.__description = description
        self.__weight = weight
        self.__delivery_fee = delivery_fee
        self.__destination = destination

    @property
    def TrackingCode(self):
        return self.__tracking_code

    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if value.strip() != "":
            self.__description = value

    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if value > 0:
            self.__weight = value

    @property
    def DeliveryFee(self):
        return self.__delivery_fee

    @property
    def Destination(self):
        return self.__destination

    @Destination.setter
    def Destination(self, value):
        self.__destination = value

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self.__delivery_fee = new_fee

    def PrintShipment(self):
        print("\n--- Shipment Information ---")
        print("Tracking Code:", self.TrackingCode)
        print("Description:", self.Description)
        print("Weight:", self.Weight, "KG")
        print("Delivery Fee:", self.DeliveryFee, "EGP")
        print("Destination:", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    def __getitem__(self, index):
        if isinstance(index, int) and 0 <= index < 10:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if isinstance(index, int) and 0 <= index < 10:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True

        return False


# main
def main():
    # Console Application Code

    center = DeliveryCenter()

    for i in range(3):
        print("\nEnter Shipment", i + 1, "Data")

        tracking_code = input("Tracking Code: ")
        description = input("Description: ")

        weight = float(input("Weight: "))
        while weight <= 0:
            print("Weight must be greater than zero.")
            weight = float(input("Weight: "))

        delivery_fee = float(input("Delivery Fee: "))

        city = input("City: ")
        street = input("Street: ")
        building_number = int(input("Building Number: "))

        address = DeliveryAddress(city, street, building_number)

        shipment = Shipment(
            tracking_code,
            description,
            weight,
            delivery_fee,
            address
        )

        if center.AddShipment(shipment):
            print("\nShipment added successfully.")

    print("\n--- All Shipments ---")

    for i in range(3):
        shipment = center[i]

        if shipment is not None:
            shipment.PrintShipment()

    search_code = input("\nEnter a tracking code to search: ")

    found = False

    for i in range(10):
        shipment = center[i]

        if shipment is not None:
            if shipment.TrackingCode == search_code:
                print("\nShipment found:")
                print(shipment.TrackingCode, "-", shipment.Description)
                found = True
                break

    if not found:
        print("Shipment not found.")

    print("\n--- Address Copy Behavior ---")

    address1 = DeliveryAddress("Cairo", "Tahrir Street", 15)

    address2 = copy.copy(address1)

    address2.city = "Alex"

    print("Original Address:", address1.GetFullAddress())
    print("Copied Address:", address2.GetFullAddress())


main()
