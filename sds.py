
import copy


# Classes

class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        if tracking_code is None or tracking_code.strip() == "":
            raise ValueError("Tracking Code cannot be empty")

        self.__tracking_code = tracking_code
        self.__description = ""
        self.__weight = 0
        self.__delivery_fee = 0
        self.__destination = None

        self.Description = description
        self.Weight = weight
        self.__set_delivery_fee(delivery_fee)
        self.Destination = destination

    @property
    def TrackingCode(self):
        return self.__tracking_code

    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if value is not None and value.strip() != "":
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

    def __set_delivery_fee(self, value):
        if value > 0:
            self.__delivery_fee = value
        else:
            raise ValueError("Delivery Fee must be greater than zero")

    @property
    def Destination(self):
        return self.__destination

    @Destination.setter
    def Destination(self, value):
        if (isinstance(value, DeliveryAddress)
                and value.City.strip() != ""
                and value.Street.strip() != ""):
            self.__destination = value
        else:
            raise ValueError("Destination cannot be empty")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self.__set_delivery_fee(new_fee)

    def PrintShipment(self):
        print("Tracking Code :", self.TrackingCode)
        print("Description   :", self.Description)
        print("Weight        :", self.Weight, "KG")
        print("Delivery Fee  :", self.DeliveryFee, "EGP")
        print("Destination   :", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.EstimatedCost, "EGP")


class StandardShipment(Shipment):
    def PrintShipment(self):
        print("\nStandard Shipment")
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
        print("\nExpress Shipment")
        print("Tracking Code :", self.TrackingCode)
        print("Description   :", self.Description)
        print("Weight        :", self.Weight, "KG")
        print("Delivery Fee  :", self.DeliveryFee, "EGP")
        print("Extra Fee     :", self.ExtraFee, "EGP")
        print("Destination   :", self.Destination.GetFullAddress())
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
        if value is not None and value.strip() != "":
            self.__destination_country = value
        else:
            raise ValueError("Destination Country cannot be empty")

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
        print("\nInternational Shipment")
        print("Tracking Code      :", self.TrackingCode)
        print("Description        :", self.Description)
        print("Weight             :", self.Weight, "KG")
        print("Delivery Fee       :", self.DeliveryFee, "EGP")
        print("Destination Country:", self.DestinationCountry)
        print("Customs Fee        :", self.CustomsFee, "EGP")
        print("Destination        :", self.Destination.GetFullAddress())
        print("Estimated Cost     :", self.EstimatedCost, "EGP")


class DeliveryCenter:
    CAPACITY = 20

    def __init__(self, center_name):
        if center_name.strip() == "":
            raise ValueError("Center Name cannot be empty")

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

    def FindShipment(self, tracking_code):
        for i in range(20):
            shipment = self[i]

            if shipment is not None:
                if shipment.TrackingCode == tracking_code:
                    return shipment

        return None

    def RemoveShipment(self, tracking_code):
        for i in range(20):
            shipment = self[i]

            if shipment is not None:
                if shipment.TrackingCode == tracking_code:
                    self[i] = None
                    return True

        return False

    def PrintAllShipments(self):
        print("\n================================")
        print("Delivery Center:", self.CenterName)
        print("================================")

        found = False

        for i in range(20):
            shipment = self[i]

            if shipment is not None:
                shipment.PrintShipment()
                print("--------------------------------")
                found = True

        if not found:
            print("No shipments found")


def read_text(prompt):
    while True:
        value = input(prompt).strip()

        if value != "":
            return value

        print("This field cannot be empty.")


def read_number(prompt, number_type, allow_zero=False):
    while True:
        try:
            value = number_type(input(prompt))

            if allow_zero and value >= 0:
                return value

            if not allow_zero and value > 0:
                return value

            print("Invalid value. Please try again.")

        except ValueError:
            print("Please enter a valid number.")


def read_address():
    city = read_text("City: ")
    street = read_text("Street: ")
    building_number = read_number("Building Number: ", int)

    return DeliveryAddress(city, street, building_number)


def read_shipment(shipment_type):
    while True:
        try:
            tracking_code = read_text("Tracking Code: ")
            description = read_text("Description: ")
            weight = read_number("Weight: ", float)
            delivery_fee = read_number("Delivery Fee: ", float)

            address = read_address()

            if shipment_type == "standard":
                return StandardShipment(
                    tracking_code, description, weight,
                    delivery_fee, address
                )

            elif shipment_type == "express":
                extra_fee = read_number(
                    "Extra Fee: ", float, True
                )

                return ExpressShipment(
                    tracking_code, description, weight,
                    delivery_fee, address, extra_fee
                )

            elif shipment_type == "international":
                country = read_text("Destination Country: ")
                customs_fee = read_number(
                    "Customs Fee: ", float, True
                )

                return InternationalShipment(
                    tracking_code, description, weight,
                    delivery_fee, address, country, customs_fee
                )

        except ValueError as e:
            print("Error:", e)
            print("Please enter the shipment data again.")


# main

def main():
    center_name = read_text("Enter Delivery Center Name: ")
    center = DeliveryCenter(center_name)

    print("\nEnter Standard Shipment Data")
    shipment1 = read_shipment("standard")
    center.AddShipment(shipment1)
    print("Shipment Added Successfully.")

    print("\nEnter Express Shipment Data")
    shipment2 = read_shipment("express")
    center.AddShipment(shipment2)
    print("Shipment Added Successfully.")

    print("\nEnter International Shipment Data")
    shipment3 = read_shipment("international")
    center.AddShipment(shipment3)
    print("Shipment Added Successfully.")

    center.PrintAllShipments()

    search_code = input(
        "\nEnter Tracking Code to Search: "
    ).strip()

    found = center.FindShipment(search_code)

    if found is not None:
        print("\nShipment Found:")
        print(found.TrackingCode, "-", found.Description)
        found.PrintShipment()
    else:
        print("Shipment not found.")

    remove_code = input(
        "\nEnter Tracking Code to Remove: "
    ).strip()

    if center.RemoveShipment(remove_code):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment not found.")

    print("\nRemaining Shipments")
    center.PrintAllShipments()

    print("\nAddress Copy Demonstration")

    address1 = DeliveryAddress("Cairo", "Tahrir Street", 15)
    address2 = copy.copy(address1)

    address2.City = "Alex"

    print("Original Address:", address1.GetFullAddress())
    print("Copied Address:", address2.GetFullAddress())


main()
