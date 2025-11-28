// this entire function is meant to load flight data from the backend server and display it on the webpage
async function loadFlights()
{
    const response = await fetch('http://127.0.0.1:5000/flights') // await means we wait for the fetch operation to complete, fetch gets data from the specified URL, the data can be in various formats like JSON, text, etc.
    const result = await response.json() // here, we wait for the response to be converted to JSON format, it will not proceed until the conversion is complete, and we store the resulting JSON data in the variable result
    
    console.log("The Result is.....")
    console.log(result) 

    const flightsList = document.getElementById("flight-list") //we get the HTML element with the ID "flight-list" to display the flight data, we store it in a variable called flightsList because we will use it to add flight cards
    flightsList.innerText = "" // we clear any existing text in the flightsList element before adding new flight cards

    result.forEach(flight => { // we loop through each flight in the result array using forEach
        const card = document.createElement("div") // for each flight, we create a new div element to represent the flight card
        card.classList.add("flight-card")          // we add the class "flight-card" to the div for styling purposes
        
        // we set the inner HTML of the card to include flight details like flight number, destination, price, and a booking button
        card.innerHTML = `<h3> ${flight.flightNumber} </h3> 
                            <p> Destination: ${flight.destination} </p> 
                            <p> Price: $${flight.price} </p> 
                            <button>Book Flight!</button> `
        
        // we append the created card to the flightsList element so it becomes visible on the webpage, appendChild adds the new card as a child of flightsList, which flightsList refers to the parent element where all flight cards are displayed
        flightsList.appendChild(card)
    });


}

loadFlights()