from tkinter import *
from aircraft import *
from flight import *
from airline import *
from tkinter import messagebox
from tkinter import filedialog
from tkinter import simpledialog

aircrafts = []
flights = []
airports = []
costs = []


# ---------- AIRCRAFTS ----------
def ShowAircrafts():
    text = ""
    i = 0
    while i < len(aircrafts):
        text = text + aircrafts[i].callsign + " " + aircrafts[i].type + " " + str(aircrafts[i].capacity) + "\n"
        i = i + 1
    aircraftsLabel.delete("1.0", END)  # empties the box
    aircraftsLabel.insert("1.0", text)


def LoadAClick():
    filename = filedialog.askopenfilename(title="Aircrafts file")
    if filename == "":
        return
    loaded = LoadAircrafts(filename)
    if len(loaded) == 0:
        messagebox.showerror("Error", "File not found or without valid lines")
        return
    aircrafts.clear()
    i = 0
    while i < len(loaded):
        AddAircraft(aircrafts, loaded[i])
        i = i + 1
    ShowAircrafts()


def AddAClick():
    parts = aircraftEntry.get().split()
    if len(parts) != 4:
        messagebox.showerror("Error", "Format: callsign type capacity airport")
        return
    try:
        capacity = int(parts[2])
    except:
        messagebox.showerror("Error", "Capacity must be a number")
        return
    AddAircraft(aircrafts, Aircraft(parts[0], parts[1], capacity, parts[3]))
    ShowAircrafts()


def RemoveAClick():
    result = RemoveAircraft(aircrafts, aircraftEntry.get().strip())
    if result == -1:
        messagebox.showerror("Error", "Callsign not found")
    ShowAircrafts()


def SaveAClick():
    filename = filedialog.asksaveasfilename(defaultextension=".txt")
    if filename != "":
        SaveAircrafts(aircrafts, filename)


# ---------- FLIGHTS ----------
def ShowFlights():
    text = ""
    i = 0
    while i < len(flights):
        f = flights[i]
        a = f.assignedA
        b = f.assignedB
        c = f.assignedC
        if a == "":
            a = "-"
        if b == "":
            b = "-"
        if c == "":
            c = "-"
        text = text + f.id + " " + f.DepartureAirport + " " + f.ArrivalAirport + " "
        text = text + f.DepartureTime + " " + f.ArrivalTime + " " + str(f.passengers)
        text = text + "  A:" + a + " B:" + b + " C:" + c + "\n"
        i = i + 1
    flightsLabel.delete("1.0", END)
    flightsLabel.insert("1.0", text)


def LoadFClick():
    filename = filedialog.askopenfilename(title="Flights file")
    if filename == "":
        return
    loaded = LoadFlights(filename)
    if len(loaded) == 0:
        messagebox.showerror("Error", "File not found or without valid lines")
        return
    flights.clear()
    i = 0
    while i < len(loaded):
        AddFlight(flights, loaded[i])
        i = i + 1
    ShowFlights()


def AddFClick():
    p = flightEntry.get().split()
    if len(p) != 6:
        messagebox.showerror("Error", "Format: id depTime arrTime depAirport arrAirport passengers")
        return
    try:
        passengers = int(p[5])
        TimeToMinutes(p[1])
        TimeToMinutes(p[2])
    except:
        messagebox.showerror("Error", "Passengers must be a number and times HH:MM")
        return
    AddFlight(flights, Flight(p[0], p[3], p[4], p[1], p[2], passengers))
    ShowFlights()


def RemoveFClick():
    result = RemoveFlight(flights, flightEntry.get().strip())
    if result == -1:
        messagebox.showerror("Error", "Flight ID not found")
    ShowFlights()


def SaveFClick():
    filename = filedialog.asksaveasfilename(defaultextension=".txt")
    if filename != "":
        SaveFlights(flights, filename)


def ShowAirports():
    text = ""
    i = 0
    while i < len(airports):
        a = airports[i]
        text = text + a.icao + " " + str(a.latitude) + " " + str(a.longitude) + "\n"
        i = i + 1
    airportsLabel.delete("1.0", END)
    airportsLabel.insert("1.0", text)


def LoadPClick():
    filename = filedialog.askopenfilename(title="Airports file")
    if filename == "":
        return
    loaded = LoadAirports(filename)
    if len(loaded) == 0:
        messagebox.showerror("Error", "File not found or without valid lines")
        return
    airports.clear()
    i = 0
    while i < len(loaded):
        AddAirport(airports, loaded[i])
        i = i + 1
    ShowAirports()


def AddPClick():
    parts = airportEntry.get().split()
    if len(parts) != 3:
        messagebox.showerror("Error", "Format: ICAO latitude longitude")
        return
    try:
        latitude = float(parts[1])
        longitude = float(parts[2])
    except:
        messagebox.showerror("Error", "Latitude and longitude must be numbers")
        return
    AddAirport(airports, Airport(parts[0], latitude, longitude))
    ShowAirports()


def RemovePClick():
    result = RemoveAirport(airports, airportEntry.get().strip())
    if result == -1:
        messagebox.showerror("Error", "ICAO code not found")
    ShowAirports()


def SavePClick():
    filename = filedialog.asksaveasfilename(defaultextension=".txt")
    if filename != "":
        SaveAirports(airports, filename)

def AssignClick(algorithm):
    if len(aircrafts) == 0 or len(flights) == 0:
        messagebox.showerror("Error", "Load the aircrafts and the flights first")
        return
    airline = Airline("OY", aircrafts, flights)
    if algorithm == "A":
        AssignA(airline)
    if algorithm == "B":
        AssignB(airline)
    if algorithm == "C":
        AssignC(airline)
    ShowFlights()
    assigned = len(AssignedFlights(flights, algorithm))
    unassigned = len(UnassignedFlights(flights, algorithm))
    messagebox.showinfo("Algorithm " + algorithm, "Assigned: " + str(assigned) + "\nNot assigned: " + str(unassigned))


def ShowResultClick(algorithm):
    assigned = AssignedFlights(flights, algorithm)
    unassigned = UnassignedFlights(flights, algorithm)

    text1 = "ASSIGNED FLIGHTS (" + str(len(assigned)) + ")\n"
    i = 0
    while i < len(assigned):
        f = assigned[i]
        text1 = text1 + f.id + " " + f.DepartureAirport + "->" + f.ArrivalAirport + " " + f.DepartureTime + "  " + GetAssigned(f, algorithm) + "\n"
        i = i + 1

    text2 = "NOT ASSIGNED FLIGHTS (" + str(len(unassigned)) + ")\n"
    i = 0
    while i < len(unassigned):
        f = unassigned[i]
        text2 = text2 + f.id + " " + f.DepartureAirport + "->" + f.ArrivalAirport + " " + f.DepartureTime + " pass:" + str(f.passengers) + "\n"
        i = i + 1

    resultWindow = Toplevel(window)
    resultWindow.title("Result of algorithm " + algorithm)
    Label(resultWindow, text=text1, justify=LEFT, anchor="nw", bg="white").grid(row=0, column=0, padx=5, pady=5, sticky=N + S + E + W)
    Label(resultWindow, text=text2, justify=LEFT, anchor="nw", bg="white").grid(row=0, column=1, padx=5, pady=5, sticky=N + S + E + W)


def EndOfDayClick(algorithm):
    if len(aircrafts) == 0:
        messagebox.showerror("Error", "Load the aircrafts first")
        return
    filename = filedialog.asksaveasfilename(defaultextension=".txt", title="New aircraft file (end of day)")
    if filename != "":
        airline = Airline("OY", aircrafts, flights)
        SaveAircrafts(EndOfDayAircrafts(airline, algorithm), filename)
        messagebox.showinfo("Saved", "File for the next day saved")

def PlotClick():
    if len(flights) == 0:
        messagebox.showerror("Error", "Load the flights first")
        return
    airline = Airline("OY", aircrafts, flights)
    PlotFlights(airline)

def RoutesClick(algorithm):
    callsign = simpledialog.askstring("Routes", "Callsign of the aircraft (for example OY-PSA):")
    if callsign == None or callsign.strip() == "":
        return                                  # the user closed the window or left it empty
    airline = Airline("OY", aircrafts, flights)
    routes = PlotRoutes(airline, airports, callsign.strip(), algorithm)
    if routes == 0:
        messagebox.showerror("Error", "No routes: check the callsign, that the algorithm was run and that the airports are loaded")


def LoadPosClick():
    filename = filedialog.askopenfilename(title="Initial positions file")
    if filename == "":
        return
    updated = ApplyInitialPositions(aircrafts, filename)
    if updated == 0:
        messagebox.showerror("Error", "No aircraft updated: load the aircrafts first and check the file")
    ShowAircrafts()


def LoadCostsClick():
    filename = filedialog.askopenfilename(title="costs.txt")
    if filename == "":
        return
    loaded = LoadCosts(filename)
    if len(loaded) == 0:
        messagebox.showerror("Error", "File not found or without TICKET, SALARY and FUELPERMINUTE")
        return
    costs.clear()
    i = 0
    while i < len(loaded):
        costs.append(loaded[i])
        i = i + 1
    messagebox.showinfo("Costs", "Costs loaded")


def ProfitClick():
    if len(costs) == 0:
        messagebox.showerror("Error", "Load the costs first")
        return
    airline = Airline("OY", aircrafts, flights)
    text = ""
    algorithms = ["A", "B", "C"]
    i = 0
    while i < len(algorithms):
        result = Profit(airline, airports, costs, algorithms[i])
        text = text + "Algorithm " + algorithms[i] + "\n"
        text = text + "   Revenue:  " + str(round(result[0], 2)) + "\n"
        text = text + "   Expenses: " + str(round(result[1], 2)) + "\n"
        text = text + "   Profit:   " + str(round(result[2], 2)) + "\n\n"
        i = i + 1
    messagebox.showinfo("Profit", text)


def PdfClick(algorithm):
    callsign = simpledialog.askstring("PDF", "Callsign of the aircraft (for example OY-PSA):")
    if callsign == None or callsign.strip() == "":
        return
    filename = filedialog.asksaveasfilename(defaultextension=".pdf", title="Save plan")
    if filename == "":
        return
    airline = Airline("OY", aircrafts, flights)
    count = PlanPdf(airline, callsign.strip(), algorithm, filename)
    if count == 0:
        messagebox.showerror("Error", "This aircraft has no flights assigned with this algorithm")
    else:
        messagebox.showinfo("PDF", "PDF created with " + str(count) + " flights")

def MakeButton(text, color, textColor, command, row, column):
    button = Button(window, text=text, bg=color, fg=textColor, command=command)
    button.grid(row=row, column=column, columnspan=2, padx=5, pady=5, sticky=N + S + E + W)


# ---------- WINDOW ----------
# ---------- WINDOW ----------
def MakeButton(parent, text, color, textColor, command, row, column):
    button = Button(parent, text=text, bg=color, fg=textColor, command=command)
    button.grid(row=row, column=column, padx=5, pady=5, sticky=N + S + E + W)


def OpenAlgorithms():
    # Second window with the algorithms, results, plots and PDFs
    win = Toplevel(window)
    win.title("Algorithms, results and plots")

    Label(win, text="Write the callsign in the aircrafts box of the main window to use Routes and PDF",
          font=("Courier", 9)).grid(row=0, column=0, columnspan=3, padx=5, pady=5)

    Label(win, text="ALGORITHM A", font=("Courier", 12, "bold")).grid(row=1, column=0, padx=5, pady=5)
    Label(win, text="ALGORITHM B", font=("Courier", 12, "bold")).grid(row=1, column=1, padx=5, pady=5)
    Label(win, text="ALGORITHM C", font=("Courier", 12, "bold")).grid(row=1, column=2, padx=5, pady=5)

    MakeButton(win, "Assign flights", "purple", "white", lambda: AssignClick("A"), 2, 0)
    MakeButton(win, "Assign flights", "purple", "white", lambda: AssignClick("B"), 2, 1)
    MakeButton(win, "Assign flights", "purple", "white", lambda: AssignClick("C"), 2, 2)

    MakeButton(win, "Show result", "grey", "black", lambda: ShowResultClick("A"), 3, 0)
    MakeButton(win, "Show result", "grey", "black", lambda: ShowResultClick("B"), 3, 1)
    MakeButton(win, "Show result", "grey", "black", lambda: ShowResultClick("C"), 3, 2)

    MakeButton(win, "Save end-of-day aircrafts", "red", "white", lambda: EndOfDayClick("A"), 4, 0)
    MakeButton(win, "Save end-of-day aircrafts", "red", "white", lambda: EndOfDayClick("B"), 4, 1)
    MakeButton(win, "Save end-of-day aircrafts", "red", "white", lambda: EndOfDayClick("C"), 4, 2)

    MakeButton(win, "Routes of the aircraft", "yellow", "black", lambda: RoutesClick("A"), 5, 0)
    MakeButton(win, "Routes of the aircraft", "yellow", "black", lambda: RoutesClick("B"), 5, 1)
    MakeButton(win, "Routes of the aircraft", "yellow", "black", lambda: RoutesClick("C"), 5, 2)

    MakeButton(win, "PDF plan of the aircraft", "blue", "white", lambda: PdfClick("A"), 6, 0)
    MakeButton(win, "PDF plan of the aircraft", "blue", "white", lambda: PdfClick("B"), 6, 1)
    MakeButton(win, "PDF plan of the aircraft", "blue", "white", lambda: PdfClick("C"), 6, 2)

    MakeButton(win, "Plot flights per hour", "orange", "black", PlotClick, 7, 0)
    MakeButton(win, "Show profit (A, B, C)", "orange", "black", ProfitClick, 7, 1)


window = Tk()
window.title("Airline")
window.geometry("1400x700")
r = 0
while r < 7:
    if r == 2:
        window.rowconfigure(r, weight=10)
    else:
        window.rowconfigure(r, weight=1)
    r = r + 1
c = 0
while c < 6:
    window.columnconfigure(c, weight=1)
    c = c + 1

titleLabel = Label(window, text="Airline", font=("Courier", 20, "italic"))
titleLabel.grid(row=0, column=0, columnspan=6, padx=5, pady=5, sticky=N + S + E + W)

# titles
Label(window, text="AIRCRAFTS (callsign type capacity airport)").grid(row=1, column=0, columnspan=2, sticky=N + S + E + W)
Label(window, text="FLIGHTS (id depTime arrTime depAirport arrAirport passengers)").grid(row=1, column=2, columnspan=2, sticky=N + S + E + W)
Label(window, text="AIRPORTS (ICAO latitude longitude)").grid(row=1, column=4, columnspan=2, sticky=N + S + E + W)

# lists (Text boxes: use the mouse wheel to scroll)
aircraftsLabel = Text(window, width=20, height=10, font=("Courier", 9))
aircraftsLabel.grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky=N + S + E + W)
flightsLabel = Text(window, width=20, height=10, font=("Courier", 9))
flightsLabel.grid(row=2, column=2, columnspan=2, padx=5, pady=5, sticky=N + S + E + W)
airportsLabel = Text(window, width=20, height=10, font=("Courier", 9))
airportsLabel.grid(row=2, column=4, columnspan=2, padx=5, pady=5, sticky=N + S + E + W)

# entries
aircraftEntry = Entry(window)
aircraftEntry.grid(row=3, column=0, columnspan=2, padx=5, pady=5, sticky=N + S + E + W)
flightEntry = Entry(window)
flightEntry.grid(row=3, column=2, columnspan=2, padx=5, pady=5, sticky=N + S + E + W)
airportEntry = Entry(window)
airportEntry.grid(row=3, column=4, columnspan=2, padx=5, pady=5, sticky=N + S + E + W)

# buttons of aircrafts
Button(window, text="Load", bg='green', fg="white", command=LoadAClick).grid(row=4, column=0, padx=5, pady=5, sticky=N + S + E + W)
Button(window, text="Add", bg='green', fg="white", command=AddAClick).grid(row=4, column=1, padx=5, pady=5, sticky=N + S + E + W)
Button(window, text="Remove", bg='green', fg="white", command=RemoveAClick).grid(row=5, column=0, padx=5, pady=5, sticky=N + S + E + W)
Button(window, text="Save", bg='green', fg="white", command=SaveAClick).grid(row=5, column=1, padx=5, pady=5, sticky=N + S + E + W)

# buttons of flights
Button(window, text="Load", bg='blue', fg="white", command=LoadFClick).grid(row=4, column=2, padx=5, pady=5, sticky=N + S + E + W)
Button(window, text="Add", bg='blue', fg="white", command=AddFClick).grid(row=4, column=3, padx=5, pady=5, sticky=N + S + E + W)
Button(window, text="Remove", bg='blue', fg="white", command=RemoveFClick).grid(row=5, column=2, padx=5, pady=5, sticky=N + S + E + W)
Button(window, text="Save", bg='blue', fg="white", command=SaveFClick).grid(row=5, column=3, padx=5, pady=5, sticky=N + S + E + W)

# buttons of airports
Button(window, text="Load", bg='orange', fg="black", command=LoadPClick).grid(row=4, column=4, padx=5, pady=5, sticky=N + S + E + W)
Button(window, text="Add", bg='orange', fg="black", command=AddPClick).grid(row=4, column=5, padx=5, pady=5, sticky=N + S + E + W)
Button(window, text="Remove", bg='orange', fg="black", command=RemovePClick).grid(row=5, column=4, padx=5, pady=5, sticky=N + S + E + W)
Button(window, text="Save", bg='orange', fg="black", command=SavePClick).grid(row=5, column=5, padx=5, pady=5, sticky=N + S + E + W)

# last row: initial positions, costs and the second window
Button(window, text="Load initial positions", bg='orange', fg="black", command=LoadPosClick).grid(row=6, column=0, columnspan=2, padx=5, pady=5, sticky=N + S + E + W)
Button(window, text="Load costs.txt", bg='orange', fg="black", command=LoadCostsClick).grid(row=6, column=2, columnspan=2, padx=5, pady=5, sticky=N + S + E + W)
Button(window, text="Algorithms, results and plots", bg='purple', fg="white", command=OpenAlgorithms).grid(row=6, column=4, columnspan=2, padx=5, pady=5, sticky=N + S + E + W)

window.mainloop()