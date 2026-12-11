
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

import copy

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
        self.Description = description
        self.Weight = weight
        self.DeliveryFee = delivery_fee
        self.Destination = destination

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
        else:
            raise ValueError("Description cannot be empty")

    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if value > 0:
            self.__weight = value
        else:
            raise ValueError("Weight must be greater than zero")

    @property
    def DeliveryFee(self):
        return self.__delivery_fee

    @DeliveryFee.setter
    def DeliveryFee(self, value):
        if value > 0:
            self.__delivery_fee = value
        else:
            raise ValueError("Delivery Fee must be greater than zero")

    @property
    def Destination(self):
        return self.__destination

    @Destination.setter
    def Destination(self, value):
        if (value is not None and
            value.city.strip() != "" and
            value.street.strip() != ""):
            self.__destination = value
        else:
            raise ValueError("Destination cannot be empty")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        self.DeliveryFee = new_fee

    def PrintShipment(self):
        print("Tracking Code :", self.TrackingCode)
        print("Description   :", self.Description)
        print("Weight        :", self.Weight, "KG")
        print("Delivery Fee  :", self.DeliveryFee, "EGP")
        print("Destination   :", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class StandardShipment(Shipment):
    def PrintShipment(self):
        print("\nStandard Shipment\n")
        super().PrintShipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight,
                 delivery_fee, destination, extra_fee):
        super().__init__(tracking_code, description, weight,
                         delivery_fee, destination)
        self.ExtraFee = extra_fee

    @property
    def ExtraFee(self):
        return self.__extra_fee

    @ExtraFee.setter
    def ExtraFee(self, value):
        if value >= 0:
            self.__extra_fee = value
        else:
            raise ValueError("Extra Fee cannot be negative")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5) + self.ExtraFee

    def PrintShipment(self):
        print("\nExpress Shipment\n")
        print("Tracking Code :", self.TrackingCode)
        print("Description   :", self.Description)
        print("Weight        :", self.Weight, "KG")
        print("Delivery Fee  :", self.DeliveryFee, "EGP")
        print("Extra Fee     :", self.ExtraFee, "EGP")
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight,
                 delivery_fee, destination, destination_country,
                 customs_fee):
        super().__init__(tracking_code, description, weight,
                         delivery_fee, destination)
        self.DestinationCountry = destination_country
        self.CustomsFee = customs_fee

    @property
    def DestinationCountry(self):
        return self.__destination_country

    @DestinationCountry.setter
    def DestinationCountry(self, value):
        if value.strip() != "":
            self.__destination_country = value
        else:
            raise ValueError("Country cannot be empty")

    @property
    def CustomsFee(self):
        return self.__customs_fee

    @CustomsFee.setter
    def CustomsFee(self, value):
        if value >= 0:
            self.__customs_fee = value
        else:
            raise ValueError("Customs Fee cannot be negative")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5) + self.CustomsFee

    def PrintShipment(self):
        print("\nInternational Shipment\n")
        print("Tracking Code      :", self.TrackingCode)
        print("Description        :", self.Description)
        print("Weight             :", self.Weight, "KG")
        print("Delivery Fee       :", self.DeliveryFee, "EGP")
        print("Destination        :", self.Destination.GetFullAddress())
        print("Destination Country:", self.DestinationCountry)
        print("Customs Fee        :", self.CustomsFee, "EGP")
        print("Estimated Cost     :", self.EstimatedCost, "EGP")


class DeliveryCenter:
    def __init__(self, center_name):
        self.__center_name = center_name
        self.__shipments = [None] * 20

    @property
    def CenterName(self):
        return self.__center_name

    @property
    def Shipments(self):
        return tuple(self.__shipments)

    def __getitem__(self, index):
        if isinstance(index, int) and 0 <= index < 20:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if isinstance(index, int) and 0 <= index < 20:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def RemoveShipment(self, tracking_code):
        for i in range(20):
            shipment = self.__shipments[i]

            if shipment is not None:
                if shipment.TrackingCode == tracking_code:
                    self.__shipments[i] = None
                    return True
        return False

    def PrintAllShipments(self):
        print("\n================================")
        print("Delivery Center:", self.CenterName)
        print("================================")

        for i in range(20):
            if self.__shipments[i] is not None:
                self.__shipments[i].PrintShipment()


def main():
    center_name = input("Enter Delivery Center Name: ")
    center = DeliveryCenter(center_name)

    print("\nEnter Standard Shipment Data")

    tracking_code = input("Tracking Code: ")
    description = input("Description: ")

    while description.strip() == "":
        print("Description cannot be empty")
        description = input("Description: ")

    weight = float(input("Weight: "))
    while weight <= 0:
        print("Weight must be greater than zero")
        weight = float(input("Weight: "))

    delivery_fee = float(input("Delivery Fee: "))
    while delivery_fee <= 0:
        print("Delivery Fee must be greater than zero")
        delivery_fee = float(input("Delivery Fee: "))

    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))

    address = DeliveryAddress(city, street, building_number)

    shipment1 = StandardShipment(
        tracking_code, description, weight, delivery_fee, address
    )

    if center.AddShipment(shipment1):
        print("Shipment Added Successfully.")

    print("\nEnter Express Shipment Data")

    tracking_code = input("Tracking Code: ")
    description = input("Description: ")

    while description.strip() == "":
        print("Description cannot be empty")
        description = input("Description: ")

    weight = float(input("Weight: "))
    while weight <= 0:
        print("Weight must be greater than zero")
        weight = float(input("Weight: "))

    delivery_fee = float(input("Delivery Fee: "))
    while delivery_fee <= 0:
        print("Delivery Fee must be greater than zero")
        delivery_fee = float(input("Delivery Fee: "))

    extra_fee = float(input("Extra Fee: "))
    while extra_fee < 0:
        print("Extra Fee cannot be negative")
        extra_fee = float(input("Extra Fee: "))

    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))

    address = DeliveryAddress(city, street, building_number)

    shipment2 = ExpressShipment(
        tracking_code, description, weight,
        delivery_fee, address, extra_fee
    )

    if center.AddShipment(shipment2):
        print("Shipment Added Successfully.")

    print("\nEnter International Shipment Data")

    tracking_code = input("Tracking Code: ")
    description = input("Description: ")

    while description.strip() == "":
        print("Description cannot be empty")
        description = input("Description: ")

    weight = float(input("Weight: "))
    while weight <= 0:
        print("Weight must be greater than zero")
        weight = float(input("Weight: "))

    delivery_fee = float(input("Delivery Fee: "))
    while delivery_fee <= 0:
        print("Delivery Fee must be greater than zero")
        delivery_fee = float(input("Delivery Fee: "))

    destination_country = input("Destination Country: ")
    while destination_country.strip() == "":
        print("Country cannot be empty")
        destination_country = input("Destination Country: ")

    customs_fee = float(input("Customs Fee: "))
    while customs_fee < 0:
        print("Customs Fee cannot be negative")
        customs_fee = float(input("Customs Fee: "))

    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))

    address = DeliveryAddress(city, street, building_number)

    shipment3 = InternationalShipment(
        tracking_code, description, weight,
        delivery_fee, address, destination_country, customs_fee
    )

    if center.AddShipment(shipment3):
        print("Shipment Added Successfully.")

    center.PrintAllShipments()

    search_code = input("\nEnter Tracking Code to Search: ")

    found = False

    for i in range(20):
        shipment = center[i]

        if shipment is not None:
            if shipment.TrackingCode == search_code:
                print("\nShipment Found:")
                shipment.PrintShipment()
                found = True
                break

    if not found:
        print("Shipment Not Found.")

    remove_code = input("\nEnter Tracking Code to Remove: ")

    if center.RemoveShipment(remove_code):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment Not Found.")

    print("\nRemaining Shipments:")
    center.PrintAllShipments()

    print("\nAddress Copy Behavior")

    address1 = DeliveryAddress("Cairo", "Tahrir Street", 15)
    address2 = copy.copy(address1)

    address2.city = "Alex"

    print("Original Address:", address1.GetFullAddress())
    print("Copied Address:", address2.GetFullAddress())


main()
