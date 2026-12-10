class Airport:
    def __init__(self, icao, latitude, longitude, description="", tax=0):
        self.icao = icao
        self.latitude = latitude
        self.longitude = longitude
        self.description = description
        self.tax = tax


def PrintAirport(airport):
    # Prints in console the data of the airport
    print(airport.icao, airport.latitude, airport.longitude, airport.description)


def LoadAirports(filename):
    # Returns a list of airports read from the file. Empty list if the file does not exist
    airports = []
    try:
        file = open(filename, "r")
    except:
        return airports

    lines = file.readlines()
    file.close()

    i = 0
    while i < len(lines):
        parts = lines[i].split()
        if len(parts) >= 2:
            try:
                coordinates = parts[1].split(",")  # "-22.61,63.98" -> ["-22.61", "63.98"]
                longitude = float(coordinates[0])
                latitude = float(coordinates[1])
                description = ""
                k = 2
                while k < len(parts):
                    description = description + parts[k] + " "
                    k = k + 1
                airports.append(Airport(parts[0], latitude, longitude, description.strip()))
            except:
                print("Line ignored:", lines[i])  # also happens with the header line
        i = i + 1
    return airports


def SaveAirports(airports, filename):
    # Saves the airports in the same format as the original file
    file = open(filename, "w")
    file.write("AIRP CoordinateLongitude,Latitude Description\n")
    i = 0
    while i < len(airports):
        a = airports[i]
        file.write(a.icao + " " + str(a.longitude) + "," + str(a.latitude) + " " + a.description + "\n")
        i = i + 1
    file.close()


def PrintAirports(airports):
    # Prints in console all the airports in the list
    i = 0
    while i < len(airports):
        PrintAirport(airports[i])
        i = i + 1


def AddAirport(airports, airport):
    # Adds the airport to the list
    airports.append(airport)


def RemoveAirport(airports, icao):
    # Removes the airport with that ICAO code. Returns 0 if removed, -1 if not found
    i = 0
    while i < len(airports):
        if airports[i].icao == icao:
            airports.remove(airports[i])
            return 0
        i = i + 1
    return -1


def GetAirport(airports, icao):
    # Returns the airport with that ICAO code, or None if it is not in the list
    i = 0
    while i < len(airports):
        if airports[i].icao == icao:
            return airports[i]
        i = i + 1
    return None


# test section
if __name__ == "__main__":
    airports = LoadAirports("Airports.txt")
    PrintAirports(airports)
    AddAirport(airports, Airport("TEST", 10.5, 20.5))
    print(RemoveAirport(airports, "TEST"))       # 0
    print(RemoveAirport(airports, "ZZZZ"))       # -1
    airport = GetAirport(airports, "LEBL")
    if airport != None:
        PrintAirport(airport)
    SaveAirports(airports, "airports_saved.txt")