# railway reservation system

class Train:
    def __init__(self, train_number, train_name, source, destination, total_seats, fare):
        self.train_number = train_number
        self.train_name = train_name
        self.source = source
        self.destination = destination
        self.total_seats = total_seats
        self.fare = fare
        self.available_seats = total_seats

    def display(self):
        print(f"Train Number: {self.train_number}")
        print(f"Train Name: {self.train_name}")
        print(f"Source: {self.source}")
        print(f"Destination: {self.destination}")
        print(f"Total Seats: {self.total_seats}")
        print(f"Available Seats: {self.available_seats}")
        print(f"Fare: {self.fare}")
        
class Reservation:
    def __init__(self, pnr, passenger_name, train, seats):
        self.pnr = pnr
        self.passenger_name = passenger_name
        self.train = train
        self.seats = seats
        self.totalFare = seats * train.fare

    def display(self):
        print(f"PNR: {self.pnr}")
        print(f"Passenger Name: {self.passenger_name}")
        print(f"Train Name: {self.train.train_name}")
        print(f"Seats Booked: {self.seats}")
        print(f"Total Fare: {self.seats * self.train.fare}")

class ReservationSystem:
    def __init__(self):
        self.trains = []
        self.reservations = []

    # find methods
    def find_train(self, train_number):
        for train in self.trains:
            if train.train_number == train_number:
                return train
        return None

    def find_reservation(self, pnr):
        for reservation in self.reservations:
            if reservation.pnr == pnr:
                return reservation
        return None

    # Add Train
    def add_train(self, train_number=None, train_name=None, source=None,
                  destination=None, total_seats=None, fare=None):
        if train_number is None:
            train_number = input("Enter Train Number: ").strip()
            train_name = input("Enter Train Name: ").strip()
            source = input("Enter Source: ").strip()
            destination = input("Enter Destination: ").strip()
            total_seats = int(input("Enter Total Seats: "))
            fare = float(input("Enter Fare: "))

        if not all([train_number, train_name, source, destination]):
            message = "All train fields are required."
            print(message)
            return False, message
        if self.find_train(str(train_number)):
            message = f"Train number '{train_number}' already exists."
            print(message)
            return False, message
        if int(total_seats) <= 0:
            message = "Total seats must be greater than zero."
            print(message)
            return False, message
        if float(fare) < 0:
            message = "Fare cannot be negative."
            print(message)
            return False, message

        train = Train(
            str(train_number),
            str(train_name),
            str(source),
            str(destination),
            int(total_seats),
            float(fare),
        )
        self.trains.append(train)
        message = "Train added successfully!"
        print(message)
        return True, message
        
    # View Trains
    def view_trains(self):
        if not self.trains:
            print("\nNo trains available. Add a train first.")
            return

        print(
            f"\n{'Train Number':<15}{'Train Name':<20}{'Source':<15}"
            f"{'Destination':<15}{'Total Seats':<15}{'Available':<15}{'Fare':<10}"
        )
        print("-" * 105)

        for train in self.trains:
            print(
                f"{train.train_number:<15}{train.train_name:<20}{train.source:<15}"
                f"{train.destination:<15}{train.total_seats:<15}"
                f"{train.available_seats:<15}{train.fare:<10}"
            )
            
    # Book Ticket
    def book_ticket(self, pnr=None, passenger_name=None, train_number=None, seats=None):
        if pnr is None:
            pnr = input("Enter PNR: ").strip()
            passenger_name = input("Enter Passenger Name: ").strip()
            train_number = input("Enter Train Number: ").strip()
            seats = int(input("Enter Number of Seats: "))

        pnr = str(pnr).strip()
        passenger_name = str(passenger_name).strip()
        train_number = str(train_number).strip()
        seats = int(seats)

        if not all([pnr, passenger_name, train_number]):
            message = "PNR, passenger name, and train number are required."
            print(message)
            return False, message
        if seats <= 0:
            message = "Number of seats must be greater than zero."
            print(message)
            return False, message
        if self.find_reservation(pnr):
            message = f"PNR '{pnr}' already exists."
            print(message)
            return False, message

        train = self.find_train(train_number)
        if not train:
            message = "Train Not Found!"
            print(message)
            return False, message
        if seats > train.available_seats:
            message = "Seats Not Available!"
            print(message)
            return False, message

        train.available_seats -= seats
        reservation = Reservation(pnr, passenger_name, train, seats)
        self.reservations.append(reservation)
        message = f"Ticket booked successfully. Total fare: Rs. {reservation.totalFare:.2f}"
        print("Ticket Booked Successfully!")
        print("Total Fare Is: ", reservation.totalFare)
        return True, message
                
    # Cancel Ticket
    def cancel_ticket(self, pnr=None):
        if pnr is None:
            pnr = input("Enter PNR: ").strip()
        pnr = str(pnr).strip()
        reservation = self.find_reservation(pnr)
        
        if reservation:
            reservation.train.available_seats += reservation.seats
            self.reservations.remove(reservation)
            message = "Ticket cancelled successfully."
            print(message)
            return True, message

        message = "Reservation Not Found!"
        print(message)
        return False, message

    # View Reservations
    def view_reservations(self):
        if not self.reservations:
            print("\nNo reservations available.")
            return

        print("\nPNR\tPassenger Name\tTrain Name\tSeats Booked\tTotal Fare")
        for reservation in self.reservations:
            reservation.display()

    # Search Train
    def search_train(self, train_number=None):
        if train_number is None:
            train_number = input("Enter Train Number: ").strip()
        train = self.find_train(train_number)
        
        if train:
            print("\nTrain Number\tTrain Name\tSource\tDestination\tTotal Seats\tAvailable Seats\tFare")
            print("---------------------------")
            train.display()
            return train
        else:
            print("Train Not Found!")
            return None

    # Revenue
    def calculate_revenue(self):
        revenue = sum(r.totalFare for r in self.reservations)
        print(f"\n Total Revenue = Rs. {revenue}")
        return revenue


if __name__ == "__main__":
    import tkinter as tk

    from gui import RailwayGUI

    root = tk.Tk()
    RailwayGUI(root)
    root.mainloop()