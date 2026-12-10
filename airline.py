import matplotlib.pyplot as plt
from aircraft import *
from flight import *
from airport import *


class Airline:
    def __init__(self, name, fleet, operations):
        self.name = name
        self.fleet = fleet
        self.operations = operations


def PrintAirline(airline):
    print("Airline:", airline.name)
    print("Fleet:")
    PrintAircrafts(airline.fleet)
    print("Operations:")
    PrintFlights(airline.operations)


def IsInList(texts, text):
    i = 0
    while i < len(texts):
        if texts[i] == text:
            return True
        i = i + 1
    return False



def AssignA(airline):
    ResetAssignments(airline.operations, "A")
    used = []

    i = 0
    while i < len(airline.operations):
        flight = airline.operations[i]
        found = False
        j = 0
        while j < len(airline.fleet) and found == False:
            aircraft = airline.fleet[j]
            if aircraft.capacity >= flight.passengers and aircraft.location == flight.DepartureAirport and IsInList(used, aircraft.callsign) == False:
                flight.assignedA = aircraft.callsign
                used.append(aircraft.callsign)
                found = True
            j = j + 1
        i = i + 1



def CanChain(first, second):
    arrivalFirst = TimeToMinutes(first.DepartureTime) + FlightDuration(first)
    departureSecond = TimeToMinutes(second.DepartureTime)
    if first.ArrivalAirport == second.DepartureAirport and departureSecond - arrivalFirst >= 120:
        return True
    return False


def AssignB(airline):
    ResetAssignments(airline.operations, "B")
    fleet = airline.fleet

    count = []
    last = []
    i = 0
    while i < len(fleet):
        count.append(0)
        last.append(None)
        i = i + 1

    i = 0
    while i < len(airline.operations):
        flight = airline.operations[i]
        found = False


        j = 0
        while j < len(fleet) and found == False:
            if count[j] == 1 and fleet[j].capacity >= flight.passengers and CanChain(last[j], flight):
                flight.assignedB = fleet[j].callsign
                count[j] = 2
                found = True
            j = j + 1


        j = 0
        while j < len(fleet) and found == False:
            if count[j] == 0 and fleet[j].capacity >= flight.passengers and fleet[j].location == flight.DepartureAirport:
                flight.assignedB = fleet[j].callsign
                count[j] = 1
                last[j] = flight
                found = True
            j = j + 1
        i = i + 1



def EndOfDayAircrafts(airline, algorithm):

    result = []

    i = 0
    while i < len(airline.fleet):
        a = airline.fleet[i]
        location = a.location
        j = 0
        while j < len(airline.operations):
            if GetAssigned(airline.operations[j], algorithm) == a.callsign:
                location = airline.operations[j].ArrivalAirport
            j = j + 1
        result.append(Aircraft(a.callsign, a.type, a.capacity, location))
        i = i + 1
    return result


# ---------- PLOTS ----------
def CountFlightsPerHour(flights):
    counts = []
    h = 0
    while h < 24:
        counts.append(0)
        h = h + 1

    i = 0
    while i < len(flights):
        departure = TimeToMinutes(flights[i].DepartureTime)
        arrival = departure + FlightDuration(flights[i])
        h = 0
        while h < 24:
            if departure < (h + 1) * 60 and arrival > h * 60:
                counts[h] = counts[h] + 1
            if arrival > 1440 and arrival - 1440 > h * 60:
                counts[h] = counts[h] + 1
            h = h + 1
        i = i + 1
    return counts


def PlotFlights(airline):

    scheduled = CountFlightsPerHour(airline.operations)
    countsA = CountFlightsPerHour(AssignedFlights(airline.operations, "A"))
    countsB = CountFlightsPerHour(AssignedFlights(airline.operations, "B"))

    hours = []
    left = []
    right = []
    h = 0
    while h < 24:
        hours.append(h)
        left.append(h - 0.27)
        right.append(h + 0.27)
        h = h + 1

    plt.bar(left, scheduled, width=0.27, label="Scheduled")
    plt.bar(hours, countsA, width=0.27, label="Algorithm A")
    plt.bar(right, countsB, width=0.27, label="Algorithm B")
    plt.xticks(hours)
    plt.xlabel("Hour")
    plt.ylabel("Flights on air")
    plt.title("Flights on air in every hour")
    plt.legend()
    plt.show()


def PlotRoutes(airline, airports, callsign, algorithm):

    routes = 0
    i = 0
    while i < len(airline.operations):
        flight = airline.operations[i]
        if GetAssigned(flight, algorithm) == callsign:
            dep = GetAirport(airports, flight.DepartureAirport)
            arr = GetAirport(airports, flight.ArrivalAirport)
            if dep != None and arr != None:
                plt.plot([dep.longitude, arr.longitude], [dep.latitude, arr.latitude], marker="o")
                plt.text(dep.longitude, dep.latitude, dep.icao)
                plt.text(arr.longitude, arr.latitude, arr.icao)
                routes = routes + 1
            else:
                print("Airport not found for flight", flight.id)
        i = i + 1

    if routes > 0:
        plt.xlabel("Longitude")
        plt.ylabel("Latitude")
        plt.title("Routes of " + callsign + " (algorithm " + algorithm + ")")
        plt.grid(True)
        plt.show()
    return routes


MAXDELAY = 120          # maximum delay (minutes) algorithm C can apply to a flight


# ---------- ALGORITHM C: like B, but delaying the second flight ----------
def AssignC(airline):
    # Up to two flights per aircraft. If the second flight departs less than 2 hours
    # after the first one arrives, its departure is delayed (up to MAXDELAY minutes).
    ResetAssignments(airline.operations, "C")
    fleet = airline.fleet

    count = []
    last = []
    i = 0
    while i < len(fleet):
        count.append(0)
        last.append(None)
        i = i + 1

    i = 0
    while i < len(airline.operations):
        flight = airline.operations[i]
        found = False

        # 1) second flight of an aircraft that already has one
        j = 0
        while j < len(fleet) and found == False:
            if count[j] == 1 and fleet[j].capacity >= flight.passengers and last[j].ArrivalAirport == flight.DepartureAirport:
                gap = TimeToMinutes(flight.DepartureTime) - ArrivalMinutes(last[j], "C")
                delay = 0
                if gap < 120:
                    delay = 120 - gap
                if delay <= MAXDELAY:
                    flight.assignedC = fleet[j].callsign
                    flight.delayC = delay
                    count[j] = 2
                    found = True
            j = j + 1

        # 2) first flight of an aircraft without flights
        j = 0
        while j < len(fleet) and found == False:
            if count[j] == 0 and fleet[j].capacity >= flight.passengers and fleet[j].location == flight.DepartureAirport:
                flight.assignedC = fleet[j].callsign
                count[j] = 1
                last[j] = flight
                found = True
            j = j + 1
        i = i + 1


# ---------- PROFIT ----------
def LoadCosts(filename):
    # Returns [ticket, salary, fuel, airportTax] or [] if the file has errors
    try:
        file = open(filename, "r")
    except:
        return []
    lines = file.readlines()
    file.close()

    ticket = -1
    salary = -1
    fuel = -1
    tax = 0                                 # optional, 0 if it is not in the file
    i = 0
    while i < len(lines):
        parts = lines[i].split()
        if len(parts) == 2:
            try:
                value = float(parts[1])
                if parts[0] == "TICKET":
                    ticket = value
                if parts[0] == "SALARY":
                    salary = value
                if parts[0] == "FUELPERMINUTE":
                    fuel = value
                if parts[0] == "AIRPORTTAX":
                    tax = value
            except:
                print("Line ignored:", lines[i])
        i = i + 1

    if ticket < 0 or salary < 0 or fuel < 0:
        return []
    return [ticket, salary, fuel, tax]


def AirportTax(airports, icao, defaultTax):
    # Fee of the airport. If the airport has no own fee, the default fee is used
    airport = GetAirport(airports, icao)
    if airport != None and airport.tax > 0:
        return airport.tax
    return defaultTax


def Profit(airline, airports, costs, algorithm):
    # Returns [revenue, expenses, profit] of the flights assigned by the algorithm
    ticket = costs[0]
    salary = costs[1]
    fuel = costs[2]
    defaultTax = costs[3]
    revenue = 0
    expenses = 0

    flights = AssignedFlights(airline.operations, algorithm)
    i = 0
    while i < len(flights):
        f = flights[i]
        revenue = revenue + f.passengers * ticket
        expenses = expenses + salary
        expenses = expenses + fuel * FlightDuration(f)
        expenses = expenses + AirportTax(airports, f.DepartureAirport, defaultTax)
        expenses = expenses + AirportTax(airports, f.ArrivalAirport, defaultTax)
        i = i + 1
    return [revenue, expenses, revenue - expenses]

# ---------- PDF WITH THE PLAN OF AN AIRCRAFT ----------
def PlanPdf(airline, callsign, algorithm, filename):
    # Creates a pdf with the flights of the aircraft. Returns the number of flights
    lines = []
    lines.append("Day plan of aircraft " + callsign + " (algorithm " + algorithm + ")")
    lines.append("")

    j = 0
    while j < len(airline.fleet):
        a = airline.fleet[j]
        if a.callsign == callsign:
            lines.append("Type: " + a.type + "   Seats: " + str(a.capacity))
            lines.append("Starts the day at: " + a.location)
        j = j + 1
    lines.append("")

    count = 0
    i = 0
    while i < len(airline.operations):
        f = airline.operations[i]
        if GetAssigned(f, algorithm) == callsign:
            dep = MinutesToTime(DepartureMinutes(f, algorithm))
            arr = MinutesToTime(ArrivalMinutes(f, algorithm))
            text = "Flight " + f.id + ":  " + f.DepartureAirport + " " + dep
            text = text + "  ->  " + f.ArrivalAirport + " " + arr
            text = text + "   passengers: " + str(f.passengers)
            if algorithm == "C" and f.delayC > 0:
                text = text + "   (delayed " + str(f.delayC) + " min)"
            lines.append(text)
            count = count + 1
        i = i + 1

    if count == 0:
        return 0

    plt.figure(figsize=(8.27, 11.69))       # A4 size
    plt.axis("off")
    y = 0.95
    k = 0
    while k < len(lines):
        plt.text(0.03, y, lines[k], fontsize=10, va="top")
        y = y - 0.03
        k = k + 1
    plt.savefig(filename)
    plt.close()
    return count


if __name__ == "__main__":
    aircrafts = LoadAircrafts("Aircrafts.txt")
    flights = LoadFlights("operations.txt")
    airports = LoadAirports("Airports.txt")
    airline = Airline("OY", aircrafts, flights)
    PrintAirline(airline)

    AssignA(airline)
    print("A assigned:", len(AssignedFlights(flights, "A")), "unassigned:", len(UnassignedFlights(flights, "A")))
    AssignB(airline)
    print("B assigned:", len(AssignedFlights(flights, "B")), "unassigned:", len(UnassignedFlights(flights, "B")))

    SaveAircrafts(EndOfDayAircrafts(airline, "A"), "aircrafts_endA.txt")
    SaveAircrafts(EndOfDayAircrafts(airline, "B"), "aircrafts_endB.txt")

    PlotFlights(airline)
    if len(aircrafts) > 0:
        print("Routes drawn:", PlotRoutes(airline, airports, aircrafts[0].callsign, "B"))
    ApplyInitialPositions(aircrafts, "AircraftInitialPositions_A.txt")
    AssignC(airline)
    print("C assigned:", len(AssignedFlights(flights, "C")), "unassigned:", len(UnassignedFlights(flights, "C")))
    costs = LoadCosts("costs.txt")
    if len(costs) == 3:
        print("Profit A:", Profit(airline, airports, costs, "A"))
        print("Profit B:", Profit(airline, airports, costs, "B"))
        print("Profit C:", Profit(airline, airports, costs, "C"))
    print("PDF flights:", PlanPdf(airline, aircrafts[0].callsign, "C", "plan_test.pdf"))