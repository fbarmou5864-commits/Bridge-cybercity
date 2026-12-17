import customtkinter as ctk

app = ctk.CTk()
app.geometry("300x250")

checkboxes = []

def select_only_one(clicked_checkbox):
    # Only deselect others if the clicked box was just checked (value == 1)
    if clicked_checkbox.get() == 1:
        for cb in checkboxes:
            if cb != clicked_checkbox:
                cb.deselect()

options = ["Option 1", "Option 2", "Option 3"]

for text in options:
    cb = ctk.CTkCheckBox(app, text=text)
    # Pass the specific checkbox instance into the command
    cb.configure(command=lambda c=cb: select_only_one(c))
    cb.pack(pady=10, padx=20, anchor="w")
    checkboxes.append(cb)

app.mainloop()
check_var = ctk.StringVar(value="on")
checkbox = ctk.CTkCheckBox(app, text="Open Bridge", command=checkbox_event, variable=check_var, onvalue="on", offvalue="off")
check_var2 = ctk.StringVar(value="on")
checkbox2 = ctk.CTkCheckBox(app, text="Close Bridge", command=checkbox_event2, variable=check_var2, onvalue="on", offvalue="off")
checkbox.grid(row=2, column=0, padx=10, pady=10)
checkbox2.grid(row=2, column=3, padx=10, pady=10)
def checkbox_event():
    print("checkbox toggled, current value:", check_var.get())

def checkbox_event2():
    print("checkbox toggled, current value:", check_var2.get())