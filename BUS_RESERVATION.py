class User:
    def __init__(self, username):
        self.username = username
        self.bookedTickets = []

    def viewBookedTickets(self):
        if not self.bookedTickets:
            print("No tickets booked.")
        else:
            print("Booked Tickets:")
            for i in range(len(self.bookedTickets)):
                print(f"{i + 1}. {self.bookedTickets[i]}")


class Bus:
    def __init__(self, busNumber, source, destination, seats):
        self.busNumber = busNumber
        self.source = source
        self.destination = destination
        self.totalSeats = seats

        # True = available, False = booked
        self.availableSeats = [True] * seats

    def displayInfo(self):
        print("Bus Number:", self.busNumber)
        print("Route:", self.source, "to", self.destination)
        print("Total Seats:", self.totalSeats)

    def displayAvailableSeats(self):
        print("Available Seats:", end=" ")

        for i in range(self.totalSeats):
            if self.availableSeats[i]:
                print(i + 1, end=" ")

        print()

    def reserveSeat(self, seat):
        if 1 <= seat <= self.totalSeats and self.availableSeats[seat - 1]:
            self.availableSeats[seat - 1] = False
            return True

        return False

    def cancelSeat(self, seat):
        if 1 <= seat <= self.totalSeats:
            self.availableSeats[seat - 1] = True


class BusReservationSystem:
    def __init__(self):
        self.buses = [
            Bus("B001", "City A", "City B", 20),
            Bus("B002", "City B", "City C", 15),
            Bus("B003", "City C", "City D", 20)
        ]

        self.currentUser = None

    def loginUser(self):
        username = input("Enter username to login: ")

        self.currentUser = User(username)

        print("Login successful.")

    def displayRoutes(self):
        print("Available Routes:")

        for bus in self.buses:
            bus.displayInfo()
            bus.displayAvailableSeats()
            print()

    def bookTicket(self):
        if self.currentUser is None:
            print("Please login first.")
            return

        busChoice = int(input("Enter bus number (1-3): "))

        if busChoice < 1 or busChoice > 3:
            print("Invalid bus choice.")
            return

        seatChoice = int(input("Enter seat number to book: "))

        bus = self.buses[busChoice - 1]

        if bus.reserveSeat(seatChoice):
            ticket = (
                "Bus " + bus.busNumber +
                " Seat " + str(seatChoice)
            )

            self.currentUser.bookedTickets.append(ticket)

            print("Ticket booked successfully.")
        else:
            print("Seat is already booked or invalid.")

    def cancelTicket(self):
        if self.currentUser is None:
            print("Please login first.")
            return

        if not self.currentUser.bookedTickets:
            print("No tickets to cancel.")
            return

        self.currentUser.viewBookedTickets()

        ticketChoice = int(input("Enter ticket number to cancel: "))

        if 1 <= ticketChoice <= len(self.currentUser.bookedTickets):

            ticket = self.currentUser.bookedTickets[ticketChoice - 1]

            # Example ticket:
            # Bus B001 Seat 5

            parts = ticket.split()

            busNumber = parts[1]
            seatChoice = int(parts[3])

            if busNumber == "B001":
                busChoice = 1
            elif busNumber == "B002":
                busChoice = 2
            elif busNumber == "B003":
                busChoice = 3
            else:
                print("Invalid ticket data.")
                return

            self.buses[busChoice - 1].cancelSeat(seatChoice)

            self.currentUser.bookedTickets.pop(ticketChoice - 1)

            print("Ticket cancelled successfully.")

        else:
            print("Invalid choice.")

    def exitSystem(self):
        print("Exiting system...")

    def menu(self):

        while True:

            print("\n1. Login")
            print("2. View Routes")
            print("3. Book Ticket")
            print("4. Cancel Ticket")
            print("5. View Booked Tickets")
            print("6. Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                self.loginUser()

            elif choice == 2:
                self.displayRoutes()

            elif choice == 3:
                self.bookTicket()

            elif choice == 4:
                self.cancelTicket()

            elif choice == 5:

                if self.currentUser:
                    self.currentUser.viewBookedTickets()
                else:
                    print("Please login first.")

            elif choice == 6:
                self.exitSystem()
                break

            else:
                print("Invalid choice. Try again.")


# Main program
system = BusReservationSystem()

system.menu()
     
