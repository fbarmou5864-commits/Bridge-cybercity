# import all of our stuff (libraries, modules, etc.) 
import requests

SERVER = "http://10.135.3.166:5000/post"

payload = {"name": "bridge",
            "open/close": "open",
            "angle of opening the bridge": 45,
            "number of cars per 5 minute": 50,
            "median speed of cars": 30,
            "number of ships per day": 10,
            "median sizes of ships": 5
}
try:
    response = requests.post(SERVER, data=payload)
    response.raise_for_status()  # Raise an exception for HTTP errors
    print("Data sent to server: \n\n", payload)
except requests.exceptions.RequestException as e:
    print("Error sending data to server:", e)

print("Data sent to server: \n\n", payload)