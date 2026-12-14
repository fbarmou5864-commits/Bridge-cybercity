# import all of our stuff (libraries, modules, etc.) 
import requests
import time
import customtkinter as ctk
import random

# list our server address and port number
# this is where our server will be running
SERVER = "http://10.135.3.166:5000"

# create the GUI
app = ctk.CTk()
app.title("Bridge Controller")



n= random.randint(0, 100)  # random number of cars per 5 minute
x= random.randint(0, 100)  # random number for median speed of cars
y= random.randint(0, 30)  # random number for number of ships per day
s= random.randint(0, 10)  # random number for median sizes of ships
L= random.randint(0, 10)  # random number for median sizes of ships
M= random.randint(0, 10)  # random number for median sizes of ships
# labels and GUI elements for the windmill data
open_close = ctk.CTklabel(app, text="open/close")
button = ctk.CTkButton(app, text="open bridge", command=lambda)
button.grid(row=1, column=1, padx=10, pady=10)
button2 = ctk.CTkButton(app, text="close bridge", command=lambda)
button2.grid(row=3, column=3, padx=10, pady=10)
slider = ctk.CTkSlider(app, from_=0, to=90, number_of_steps=90, command=lambda)
slider.pack(pady=10)


number_of_cars = ctk.CTklabel(app, text="number of cars per 5 minute")
label = ctk.CTklabel(app, text=n)


median_speed = ctk.CTklabel(app, text="median speed of cars")
label2 = ctk.CTklabel(app, text=f"{x} km/h")
median_speed.grid(row=2, column=0, padx=10, pady=10)


number_of_ships = ctk.CTklabel(app, text="number of ships per day")
label3 = ctk.CTklabel(app, text=y)


sizes-large = ctk.CTklabel(app, text="median sizes of ships")
label4 = ctk.CTklabel(app, text= L)
sizes-medium = ctk.CTklabel(app, text="median sizes of ships")
label4 = ctk.CTklabel(app, text= M)
sizes-small = ctk.CTklabel(app, text="median sizes of ships")
label4 = ctk.CTklabel(app, text= s)
 


# pack and place the entries in the GUI
number_of_cars.pack(pady=10)
open_close.pack(pady=10)
median_speed.pack(pady=10)


#send payload function (for the button)
def send_payload():
    # get the values from the entries
    return n

def send_payload():
    return x

def send_payload():
    return y

def send_payload():
    return L

def send_payload():
    return M

def send_payload():
    return s





# =============PAYLOAD ==============

payload = {"name": "bridge",  
            "open/close": open_close,
            "angle of opening the bridge": slider,
            "number of cars per 5 minute": number_of_cars,
            "median speed of cars": median_speed,
            "number of ships per day": number_of_ships,
            "median sizes of ships": sizes
            }

# post to the server (the payload)
requests.post(SERVER, data=payload)

# confirm that it worked
print("Data sent to server: \n\n", payload)

# =========================================
    
          
# button to send the payload to the server
update_button = ctk.CTkButton(app, text="Update Windmill Data", command=send_payload)
update_button.pack(pady=10)

# mainloop()
app.mainloop()