import json

class FlightManager: # this class deals with flight data 
    def __init__(self, flight_file): # self represents the current instance of the class, flight_file is the parameter passed when creating an instance
        self.filename = flight_file # we store the flight file in an instance variable for later use because the data will need to be saved back to this file

        try: 
            with open(flight_file, "r") as flight_file_data: # "with" ensures the file is properly opened and closed, "open" is used to open the file in read mode, "flight_file_data" is the file object, "r" stands for read mode
                self.flightData = json.load(flight_file_data) # self., in this case, refers to the current instance of the class, and flightData is an instance variable that stores the loaded flight data from the JSON file

        except FileNotFoundError:
            print("Flight data was not found.")
            self.flightData = [] # if file not found, initialize flightData as an empty list because we still need to have this variable defined for later use
        


    def get_flights(self): # this method returns the flight data stored in the instance
        return self.flightData 


    def add_flight(self, flightNumber, destination, price, seatsAvailable): # this method adds a new flight to the flight data, taking flight details as parameters
        
        newFlightDetails = { # create a dictionary to hold the new flight details
            "flightNumber": flightNumber, 
            "destination": destination,
            "price": price,
            "seatsAvailable": seatsAvailable
        }     

        self.flightData.append(newFlightDetails) # add the new flight details to the flightData. flightData holds all flight records


    def save_flights(self): # this method saves the current flight data back to the file
            with open(self.filename, "w") as savingNewFlightData: # self.filename refers to the flight file we stored earlier, "w" stands for write mode, savingNewFlightData is the file object used to write data
                json.dump(self.flightData, savingNewFlightData, indent=4) # json.dump is used to write the flightData back to the file in JSON format, indent=4 makes the JSON file more readable by adding indentation


# we use file objects to read from and write to files, their purpose is to provide a way to interact with files on the filesystem


if __name__ == "__main__": # this block will only execute if this script is run directly, not when imported as a module
    all_flights = FlightManager("flights.json") # here we create an object of the FlightManager class, passing "flights.json" as the argument to load flight data from that file
    
    print("Before adding: ")
    print(all_flights.get_flights()) # print the flight data retrieved using the get_flights method

    all_flights.add_flight("DA-362", "Dublin", 1394.23, 43)

    print("After adding: ")
    print(all_flights.get_flights())

    all_flights.save_flights()