
class Flight:
    def __init__(self, id, DepartureAirport, ArrivalAirport, DepartureTime, ArrivalTime, passengers):
        self.id = id
        self.DepartureAirport = DepartureAirport
        self.ArrivalAirport = ArrivalAirport
        self.DepartureTime = DepartureTime
        self.ArrivalTime = ArrivalTime
        self.passengers = passengers
        self.assignedA = ""
        self.assignedB = ""
        self.assignedC = ""  # callsign assigned by algorithm C
        self.delayC = 0

def PrintFlight(Flight):
    print(Flight.id)
    print(Flight.DepartureAirport)
    print(Flight.ArrivalAirport)
    print(Flight.DepartureTime)
    print(Flight.ArrivalTime)
    print(Flight.passengers)
    print(Flight.assignedA)
    print(Flight.assignedB)

def TimeToMinutes(time):
    parts = time.split(":")
    hours = int(parts[0])
    minutes = int(parts[1])
    return hours * 60 + minutes

def FlightDuration(flight):
    departure = TimeToMinutes(flight.DepartureTime)
    arrival = TimeToMinutes(flight.ArrivalTime)
    duration = arrival - departure
    if duration < 0:                # el vol arriba l'endemà
        duration = duration + 1440
    return duration

def LoadFlights(filename):
    flights = []
    try:
        file = open(filename, "r")
    except:
        return flights

    lines = file.readlines()
    file.close()

    i = 0
    while i < len(lines):
        parts = lines[i].split()
        if len(parts) == 6:
            try:
                passengers = int(parts[5])
                flights.append(Flight(parts[0], parts[3], parts[4], parts[1], parts[2], passengers))
            except:
                print("Line ignored:", lines[i])
        i = i + 1
    return flights


def SaveFlights(flights, filename):
    file = open(filename, "w")
    i = 0
    while i < len(flights):
        f = flights[i]
        line = f.id + " " + f.DepartureTime + " " + f.ArrivalTime
        line = line + " " + f.DepartureAirport + " " + f.ArrivalAirport
        line = line + " " + str(f.passengers) + "\n"
        file.write(line)
        i = i + 1
    file.close()


def PrintFlights(flights):
    i = 0
    while i < len(flights):
        PrintFlight(flights[i])
        i = i + 1


def AddFlight(flights, flight):
    flights.append(flight)


def RemoveFlight(flights, id):
    i = 0
    while i < len(flights):
        if flights[i].id == id:
            flights.remove(flights[i])
            return 0
        i = i + 1
    return -1

def ResetAssignments(flights, algorithm):
    # Clears the assignments of the algorithm "A", "B" or "C"
    i = 0
    while i < len(flights):
        if algorithm == "A":
            flights[i].assignedA = ""
        if algorithm == "B":
            flights[i].assignedB = ""
        if algorithm == "C":
            flights[i].assignedC = ""
            flights[i].delayC = 0
        i = i + 1


def GetAssigned(flight, algorithm):
    # Returns the callsign assigned to the flight by the algorithm ("" if not assigned)
    if algorithm == "A":
        return flight.assignedA
    if algorithm == "B":
        return flight.assignedB
    return flight.assignedC


def AssignedFlights(flights, algorithm):
    # Returns the list of flights assigned by the algorithm
    result = []
    i = 0
    while i < len(flights):
        if GetAssigned(flights[i], algorithm) != "":
            result.append(flights[i])
        i = i + 1
    return result


def UnassignedFlights(flights, algorithm):
    # Returns the list of flights NOT assigned by the algorithm
    result = []
    i = 0
    while i < len(flights):
        if GetAssigned(flights[i], algorithm) == "":
            result.append(flights[i])
        i = i + 1
    return result

def MinutesToTime(minutes):
    # Converts minutes from 00:00 to a text "HH:MM"
    minutes = minutes % 1440
    hours = minutes // 60
    mins = minutes % 60
    text = ""
    if hours < 10:
        text = text + "0"
    text = text + str(hours) + ":"
    if mins < 10:
        text = text + "0"
    text = text + str(mins)
    return text


def DepartureMinutes(flight, algorithm):
    # Departure in minutes. With algorithm C the delay is added
    minutes = TimeToMinutes(flight.DepartureTime)
    if algorithm == "C":
        minutes = minutes + flight.delayC
    return minutes


def ArrivalMinutes(flight, algorithm):
    # Arrival in minutes (can be more than 1440 if it lands the next day)
    return DepartureMinutes(flight, algorithm) + FlightDuration(flight)



# test section
if __name__ == "__main__":
    flight = Flight("A11", "LEBL", "EGLL", "12:30", "14:30", 135)
    PrintFlight(flight)
    print(FlightDuration(flight))


    flights = LoadFlights("operations.txt")  # use the real name of your file
    PrintFlights(flights)
    AddFlight(flights, Flight("A99", "LEBL", "LEMD", "10:30", "11:45", 150))
    print(RemoveFlight(flights, "A99"))  # 0
    print(RemoveFlight(flights, "ZZZ"))  # -1
    SaveFlights(flights, "flights_saved.txt")

    flights[0].assignedA = "TEST"
    print(len(AssignedFlights(flights, "A")), len(UnassignedFlights(flights, "A")))  # 1 and the rest
    ResetAssignments(flights, "A")
    print(len(AssignedFlights(flights, "A")))  # 0
    print(MinutesToTime(75))  # 01:15
    print(DepartureMinutes(flight, "C"), ArrivalMinutes(flight, "C"))
