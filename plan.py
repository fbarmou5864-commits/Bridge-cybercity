# import all of our stuff (libraries, modules, etc.)
import requests
import time
import customtkinter as ctk

# list our server address and port number
# this is where our server will be running
SERVER = "http://10.135.4.13:5000"

# create the GUI
app = ctk.CTk()
app.title("Live Share Windmill Demo")

# entries for the windmill data
number_of_cars = ctk.CTkEntry(app, placeholder_text="number_of_cars")
open_close = ctk.CTkEntry(app, placeholder_text="open_close")
median_speed = ctk.CTkEntry(app, placeholder_text="median_speed")

# pack and place the entries in the GUI
number_of_cars.pack(pady=10)
open_close.pack(pady=10)
median_speed.pack(pady=10)


#send payload function (for the button)
def send_payload():
    # get the values from the entries
    number_of_cars = number_of_cars.get()
    open_close = open_close.get()
    median_speed = median_speed.get()

    # create the payload
    payload = {"name": "bridge", 
               "number of cars per minute": number_of_cars, 
               "open/close": open_close,
               "median speed of cars": median_speed}

    # post to the server (the payload)
    requests.post(SERVER, data=payload)

    # confirm that it worked
    print("Data sent to server: \n\n", payload)
          
# button to send the payload to the server
update_button = ctk.CTkButton(app, text="Update Windmill Data", command=send_payload)
update_button.pack(pady=10)

# mainloop()
app.mainloop()