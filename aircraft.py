

class Aircraft:
    def __init__(self, callsign, type, capacity, location):
        self.callsign = callsign
        self.type = type
        self.capacity = capacity
        self.location = location


def PrintAircraft(aircraft):
    print(aircraft.callsign)
    print(aircraft.type)
    print(aircraft.capacity)
    print(aircraft.location)

def LoadAircrafts(filename):
    aircrafts = []
    try:
        file = open(filename, "r")
    except:
        return aircrafts
    lines = file.readlines()
    file.close()

    i = 0
    while i < len(lines):
        parts = lines[i].split()
        if len(parts) == 3 or len(parts) == 4:
            try:
                capacity = int(parts[2])
                location = ""
                if len(parts) == 4:
                    location = parts[3]
                aircrafts.append(Aircraft(parts[0], parts[1], capacity, location))
            except:
                print("Line ignored:", lines[i])
        i = i + 1
    return aircrafts

def SaveAircrafts(aircrafts, filename):
        file = open(filename, "w")
        i = 0
        while i < len(aircrafts):
            a = aircrafts[i]
            file.write(a.callsign + " " + a.type + " " + str(a.capacity) + "" + a.location + "\n")
            i = i + 1
        file.close()

def PrintAircrafts(aircrafts):
        i = 0
        while i < len(aircrafts):
            PrintAircraft(aircrafts[i])
            i = i + 1

def AddAircraft(aircrafts, aircraft):
        aircrafts.append(aircraft)

def RemoveAircraft(aircrafts, callsign):
        i = 0
        while i < len(aircrafts):
            if aircrafts[i].callsign == callsign:
                aircrafts.remove(aircrafts[i])
                return 0
            i = i + 1
        return -1

def ApplyInitialPositions(aircrafts, filename):
    # Reads lines "CALLSIGN AIRPORT" and sets the location of each aircraft.
    # Returns how many aircraft have been updated
    try:
        file = open(filename, "r")
    except:
        return 0
    lines = file.readlines()
    file.close()

    updated = 0
    i = 0
    while i < len(lines):
        parts = lines[i].split()
        if len(parts) == 3:
            j = 0
            while j < len(aircrafts):
                if aircrafts[j].callsign == parts[0]:
                    aircrafts[j].location = parts[2]
                    updated = updated + 1
                j = j + 1
        i = i + 1
    return updated

if __name__ == "__main__":
    aircraft = Aircraft("AAAA", "A220-100", 135, "LEBL")
    PrintAircraft(aircraft)

    aircrafts = LoadAircrafts("Aircrafts.txt")
    PrintAircrafts(aircrafts)
    AddAircraft(aircrafts, Aircraft("CCCC", "B737", 189, "LEMD"))
    print(RemoveAircraft(aircrafts, "CCCC"))  # 0
    print(RemoveAircraft(aircrafts, "ZZZZ"))  # -1
    SaveAircrafts(aircrafts, "aircrafts_saved.txt")
    ApplyInitialPositions(aircrafts, "AircraftInitialPositions_A.txt")
    PrintAircrafts(aircrafts)