# import all of our stuff (libraries, modules, etc.) 
import requests
import customtkinter as ctk
import random
import threading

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


n= random.randint(0, 100)  # random number of cars per 5 minute
x= random.randint(0, 100)  # random number for median speed of cars
y= random.randint(0, 30)  # random number for number of ships per day
s= random.randint(1, 10)  # random number for median sizes of ships
l= random.randint(1, 10)  # random number for median sizes of ships
m= random.randint(1, 10)  # random number for median sizes of ships
b = "Open"

data_lock = threading.Lock()
stop_updates = threading.Event()

def update_cars():
    global n
    with data_lock:
        n = random.randint(0, 100)

def update_speed():
    global x
    with data_lock:
        x = random.randint(20, 70)

def update_ships():
    global y
    with data_lock:
        y = random.randint(0, 100)

def run_random_updates(update_function):
    while not stop_updates.wait(random.uniform(1, 5)):
        update_function()

def open_bridge():
    global b
    b = "Open"
    payload_function()

def close_bridge():
    global b
    b = "Closed"
    payload_function()



checkboxes = []

def select_only_one(clicked_checkbox):
    # Only deselect others if the clicked box was just checked (value == 1)
    if clicked_checkbox.get() == 1:
        for cb in checkboxes:
            if cb != clicked_checkbox:
                cb.deselect()
    #print value of the clicked checkbox
    print(f"{clicked_checkbox.cget('text')} checkbox toggled, current value: {clicked_checkbox.get()}")
    #if value is closed, disable slider
    if clicked_checkbox.cget('text') == "Close" and clicked_checkbox.get() == 1:
        slider.configure(state="disabled")
        #set slider value and slider label to 0
        slider.set(50)
        slider_label.configure(text=f"Angle of opening the bridge: 0 degrees")
    else:
        slider.configure(state="normal")

options = ["Open", "Close"]

for text in options:
    cb = ctk.CTkCheckBox(app, text=text)
    # Pass the specific checkbox instance into the command
    cb.configure(command=lambda c=cb: select_only_one(c))
    #grid the button in colunmbs based on index of for loop
    cb.grid(row=2, column=options.index(text)+1, padx=10, pady=10)
    checkboxes.append(cb)



def payload_function():
    # =============PAYLOAD ==============
    with data_lock:
        cars = n
        speed = x
        ships = y

    payload = {" name": "bridge",  
                " open/close": b,
                " angle of opening the bridge": f"{change_angle(slider.get())}°",
                " number of cars per 5 minute": cars,
                " median speed of cars": f"{speed} km/h",
                " number of ships per day": ships,
                " median sizes of ships": 55
                }

    # post to the server (the payload)
    requests.post(SERVER, data=payload)

    # confirm that it worked
    print("Data sent to server: \n\n", payload)

    # =========================================
# jhkjhjkh

# labels and GUI elements for the windmill data
open_close = ctk.CTkLabel(app, text="open/close")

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
open_close.grid(row=1, column=1, columnspan=2, padx=10, pady=10)

slider.grid(row=3, column=1, columnspan=2, padx=10, pady=10)
slider_label.grid(row=4, column=1, columnspan=2, padx=10, pady=10)
median_speed.grid(row=5, column=0, padx=10, pady=10)
label2.grid(row=5, column=2, padx=10, pady=10)
number_of_ships.grid(row=6, column=0, padx=10, pady=10)
label3.grid(row=6, column=2, padx=10, pady=10)
sizes_large.grid(row=7, column=0, padx=10, pady=10)
label4.grid(row=7, column=2, padx=10, pady=10)
sizes_medium.grid(row=8, column=0, padx=10, pady=10)
label5.grid(row=8, column=2, padx=10, pady=10)
sizes_small.grid(row=9, column=0, padx=10, pady=10)
label6.grid(row=9, column=2, padx=10, pady=10)



    
          
# button to send the payload to the server
button = ctk.CTkButton(app, text="Send Payload", command=payload_function)
button.grid(row=9, column=6, columnspan=2, padx=10, pady=10)

def refresh_metrics():
    with data_lock:
        cars = n
        speed = x
        ships = y

    label.configure(text=str(cars))
    label2.configure(text=f"{speed} km/h")
    label3.configure(text=str(ships))
    app.after(5000, refresh_metrics)

def close_app():
    stop_updates.set()
    app.destroy()

app.protocol("WM_DELETE_WINDOW", close_app)
app.after(0, refresh_metrics)

for update_function in (update_cars, update_speed, update_ships):
    threading.Thread(
        target=run_random_updates,
        args=(update_function,),
        daemon=True,
    ).start()

# mainloop()
app.mainloop()