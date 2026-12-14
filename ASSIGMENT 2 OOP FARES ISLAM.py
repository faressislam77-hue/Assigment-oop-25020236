class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        self.tracking_code = tracking_code
        self.set_description(description)
        self.set_weight(weight)
        self.set_delivery_fee(delivery_fee)
        self.set_destination(destination)
        self.delivery_address = delivery_address

    def set_description(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Description cannot be empty or whitespace.")
        self._description = str(value).strip()

    def get_description(self):
        return self._description

    def set_weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self._weight = value

    def get_weight(self):
        return self._weight

    def set_delivery_fee(self, value):
        if value <= 0:
            raise ValueError("DeliveryFee must be greater than 0.")
        self._delivery_fee = value

    def get_delivery_fee(self):
        return self._delivery_fee

    def set_destination(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Destination cannot be empty or whitespace.")
        self._destination = str(value).strip()

    def get_destination(self):
        return self._destination

    def update_delivery_fee(self, new_fee):
        self.set_delivery_fee(new_fee)

    def estimated_cost(self):
        return self._delivery_fee + (self._weight * 5)

    def print_shipment(self):
        print("Tracking Code :", self.tracking_code)
        print("Description   :", self._description)
        print("Weight        :", self._weight, "KG")
        print("Delivery Fee  :", self._delivery_fee, "EGP")
        print("Destination   :", self._destination)
        print("Address       :", self.delivery_address)
        print("Estimated Cost:", self.estimated_cost(), "EGP")


class StandardShipment(Shipment):
    def print_shipment(self):
        print("Standard Shipment")
        super().print_shipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.set_extra_fee(extra_fee)

    def set_extra_fee(self, value):
        if value < 0:
            raise ValueError("ExtraFee must be >= 0.")
        self._extra_fee = value

    def get_extra_fee(self):
        return self._extra_fee

    def estimated_cost(self):
        return self._delivery_fee + (self._weight * 5) + self._extra_fee

    def print_shipment(self):
        print("Express Shipment")
        super().print_shipment()
        print("Extra Fee     :", self._extra_fee, "EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.set_destination_country(destination_country)
        self.set_customs_fee(customs_fee)

    def set_destination_country(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("DestinationCountry cannot be empty or whitespace.")
        self._destination_country = str(value).strip()

    def get_destination_country(self):
        return self._destination_country

    def set_customs_fee(self, value):
        if value < 0:
            raise ValueError("CustomsFee must be >= 0.")
        self._customs_fee = value

    def get_customs_fee(self):
        return self._customs_fee

    def estimated_cost(self):
        return self._delivery_fee + (self._weight * 5) + self._customs_fee

    def print_shipment(self):
        print("International Shipment")
        super().print_shipment()
        print("Country       :", self._destination_country)
        print("Customs Fee   :", self._customs_fee, "EGP")


class DeliveryCenter:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = []

    def get_shipment(self, index):
        return self.__shipments[index]

    def set_shipment(self, index, shipment):
        self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        if len(self.__shipments) < 20:
            self.__shipments.append(shipment)
            print("Shipment Added Successfully.")
        else:
            print("Center is full.")

    def remove_shipment(self, tracking_code):
        for s in self.__shipments:
            if s.tracking_code == tracking_code:
                self.__shipments.remove(s)
                return True
        return False

    def print_all_shipments(self):
        print("Delivery Center", self.center_name)
        for s in self.__shipments:
            s.print_shipment()
            print()


def read_base_data():
    code = input("Tracking Code: ")
    desc = input("Description: ")
    weight = float(input("Weight (KG): "))
    fee = float(input("Delivery Fee: "))
    dest = input("Destination: ")
    addr = input("Delivery Address: ")
    return code, desc, weight, fee, dest, addr


def main():
    center = DeliveryCenter(input("Enter Delivery Center Name:\n"))

    print("--- Standard Shipment ---")
    std = StandardShipment(*read_base_data())

    print("--- Express Shipment ---")
    exp = ExpressShipment(*read_base_data(), float(input("Extra Fee: ")))

    print("--- International Shipment ---")
    intl = InternationalShipment(
        *read_base_data(),
        input("Destination Country: "),
        float(input("Customs Fee: "))
    )

    center.add_shipment(std)
    center.add_shipment(exp)
    center.add_shipment(intl)

    center.print_all_shipments()

    search_code = input("Enter Tracking Code to search: ")
    found = False
    for i in range(len(center._DeliveryCenter__shipments)):
        if center.get_shipment(i).tracking_code == search_code:
            center.get_shipment(i).print_shipment()
            found = True
            break
    if not found:
        print("Shipment Not Found.")

    remove_code = input("Enter Tracking Code to remove: ")
    print("Removed:", center.remove_shipment(remove_code))

    print("--- Remaining Shipments ---")
    center.print_all_shipments()


if __name__ == "__main__":
    main()