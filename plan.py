# import all of our stuff (libraries, modules, etc.) 
import requests
import time
import customtkinter as ctk
import random

# list our server address and port number
# this is where our server will be running
SERVER = "http://10.135.3.160:5550/post"

# create the GUI
app = ctk.CTk()
app.title("Bridge Controller")


#send payload function (for the button)
def send_payload():
    # get the values from the entries
    return n

def send_payload():
    return x

def send_payload():
    return y

def send_payload():
    return l

def send_payload():
    return m

def send_payload():
    return s

def change_angle(value):
    # update the label with the new value
    slider_value = int(value)
    slider_label.configure(text=f"Angle of opening the bridge: {slider_value} degrees")
    return slider_value

# time.sleep(1)  # wait for 1 second before sending the next payload





n= random.randint(0, 100)  # random number of cars per 5 minute
x= random.randint(0, 100)  # random number for median speed of cars
y= random.randint(0, 30)  # random number for number of ships per day
s= random.randint(0, 10)  # random number for median sizes of ships
l= random.randint(0, 10)  # random number for median sizes of ships
m= random.randint(0, 10)  # random number for median sizes of ships
b = "Open"

def open_bridge():
    global b
    b = "Open"
    payload_function()

def close_bridge():
    global b
    b = "Closed"
    payload_function()

def checkbox_event():
    print("checkbox toggled, current value:", check_var.get())

def checkbox_event2():
    print("checkbox toggled, current value:", check_var2.get())



def payload_function():
    # =============PAYLOAD ==============
    

    payload = {" name": "bridge",  
                " open/close": b,
                " angle of opening the bridge": f"{change_angle(slider.get())}°",
                " number of cars per 5 minute": n,
                " median speed of cars": f"{x} km/h",
                " number of ships per day": y,
                " median sizes of ships": 55
                }

    # post to the server (the payload)
    requests.post(SERVER, data=payload)

    # confirm that it worked
    print("Data sent to server: \n\n", payload)

    # =========================================


# labels and GUI elements for the windmill data
open_close = ctk.CTkLabel(app, text="open/close")
check_var = ctk.StringVar(value="on")
checkbox = ctk.CTkCheckBox(app, text="Open Bridge", command=checkbox_event, variable=check_var, onvalue="on", offvalue="off")
check_var2 = ctk.StringVar(value="on")
checkbox2 = ctk.CTkCheckBox(app, text="Close Bridge", command=checkbox_event2, variable=check_var2, onvalue="on", offvalue="off")
slider = ctk.CTkSlider(app, from_=0, to=90, number_of_steps=90, command=change_angle)
number_of_cars = ctk.CTkLabel(app, text="number of cars per 5 minute")
label = ctk.CTkLabel(app, text=n)
median_speed = ctk.CTkLabel(app, text="median speed of cars")
label2 = ctk.CTkLabel(app, text=f"{x} km/h")
number_of_ships = ctk.CTkLabel(app, text="number of ships per day")
label3 = ctk.CTkLabel(app, text=y)
sizes_large = ctk.CTkLabel(app, text="median sizes of ships")
label4 = ctk.CTkLabel(app, text= l)
sizes_medium = ctk.CTkLabel(app, text="median sizes of ships")
label5 = ctk.CTkLabel(app, text= m)
sizes_small = ctk.CTkLabel(app, text="median sizes of ships")
label6 = ctk.CTkLabel(app, text= s)
slider_label = ctk.CTkLabel(app, text="Angle of opening the bridge: 0°")



# place elements on the grid
open_close.grid(row=0, column=0, padx=10, pady=10)
checkbox.grid(row=1, column=1, padx=10, pady=10)
checkbox2.grid(row=3, column=3, padx=10, pady=10)
slider.grid(row=4, column=2, columnspan=2, padx=10, pady=10)
median_speed.grid(row=2, column=0, padx=10, pady=10)
label2.grid(row=2, column=1, padx=10, pady=10)
number_of_ships.grid(row=3, column=0, padx=10, pady=10)
label3.grid(row=3, column=1, padx=10, pady=10)
sizes_large.grid(row=4, column=0, padx=10, pady=10)
label4.grid(row=4, column=1, padx=10, pady=10)
sizes_medium.grid(row=5, column=0, padx=10, pady=10)
label5.grid(row=5, column=1, padx=10, pady=10)
sizes_small.grid(row=6, column=0, padx=10, pady=10)
label6.grid(row=6, column=1, padx=10, pady=10)
slider_label.grid(row=7, column=0, columnspan=2, padx=10, pady=10)

    
          
# button to send the payload to the server
button = ctk.CTkButton(app, text="Send Payload", command=payload_function)
button.grid(row=8, column=0, columnspan=2, padx=10, pady=10)

# mainloop()
app.mainloop()