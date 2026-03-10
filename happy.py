import tkinter as tk 
# Create a main window 
root = tk.Tk() 
root.title("Timetable Management System")
 # Function to add a class to the timetable 
def add_class(): 
 # Retrieve input from the user
    day = day_entry.get()
    time = time_entry.get() 
    subject = subject_entry.get() 
    # Display the class on the timetable 
    timetable_text.insert(tk.END, f"Day: {day}, Time: {time}, Subject: {subject}\n") 
    # Labels
day_label = tk.Label(root, text="Day:") 
time_label = tk.Label(root, text="Time:") 
subject_label = tk.Label(root, text="Subject:") 
# Entry fields 
day_entry = tk.Entry(root) 
time_entry = tk.Entry(root) 
subject_entry = tk.Entry(root) 
# Button to add a class 
add_button = tk.Button(root, text="Add Class", command=add_class) 
# Timetable display 
timetable_label = tk.Label(root, text="Timetable:") 
timetable_text = tk.Text(root, height=10, width=40) 
# Packing widgets 
day_label.pack() 
day_entry.pack() 
time_label.pack() 
time_entry.pack() 
subject_label.pack() 
subject_entry.pack() 
add_button.pack() 
timetable_label.pack() 
timetable_text.pack()
 # Start the main loop 
root.mainloop()
