
import tkinter as tk
from tkinter import ttk, messagebox
from data.sample_data import popular_cities

class BookingForm:
    def __init__(self, parent, on_add_reservation):
        self.parent = parent
        self.on_add_reservation = on_add_reservation
        self.frame = None
        self.form_vars = {}
        self.create_widgets()
    
    def create_widgets(self):
        self.frame = ttk.Frame(self.parent)
        
        # Main container
        main_container = ttk.Frame(self.frame)
        main_container.pack(expand=True, fill=tk.BOTH, padx=50, pady=20)
        
        # Form card
        form_frame = ttk.LabelFrame(main_container, text="Book a Flight", padding=20)
        form_frame.pack(anchor=tk.CENTER, fill=tk.X, expand=True)
        
        # Form description
        desc_label = ttk.Label(
            form_frame,
            text="Fill out the form below to book your flight"
        )
        desc_label.pack(anchor=tk.W, pady=(0, 20))
        
        # Initialize form variables
        self.init_form_vars()
        
        # Create form fields
        self.create_form_fields(form_frame)
        
        # Submit button
        submit_btn = ttk.Button(
            form_frame,
            text="Book Flight",
            command=self.handle_submit,
            style='Accent.TButton'
        )
        submit_btn.pack(pady=20, fill=tk.X)
    
    def init_form_vars(self):
        self.form_vars = {
            'passenger_name': tk.StringVar(),
            'email': tk.StringVar(),
            'departure': tk.StringVar(),
            'arrival': tk.StringVar(),
            'departure_date': tk.StringVar(),
            'departure_time': tk.StringVar(),
            'passengers': tk.IntVar(value=1),
            'flight_class': tk.StringVar(value='economy'),
            'special_requests': tk.StringVar()
        }
    
    def create_form_fields(self, parent):
        # Grid layout for form fields
        fields_frame = ttk.Frame(parent)
        fields_frame.pack(fill=tk.X)
        
        # Configure grid weights
        fields_frame.grid_columnconfigure(0, weight=1)
        fields_frame.grid_columnconfigure(1, weight=1)
        
        row = 0
        
        # Passenger name
        self.create_field(fields_frame, "Passenger Name", "passenger_name", row, 0, 
                         placeholder="Full name as on ID")
        
        # Email
        self.create_field(fields_frame, "Email", "email", row, 1,
                         placeholder="your.email@example.com")
        row += 1
        
        # Departure city
        self.create_combobox_field(fields_frame, "Departure City", "departure", row, 0,
                                  values=popular_cities, placeholder="e.g., New York (JFK)")
        
        # Arrival city
        self.create_combobox_field(fields_frame, "Arrival City", "arrival", row, 1,
                                  values=popular_cities, placeholder="e.g., Los Angeles (LAX)")
        row += 1
        
        # Departure date
        self.create_field(fields_frame, "Departure Date", "departure_date", row, 0,
                         field_type="date")
        
        # Departure time
        self.create_field(fields_frame, "Departure Time", "departure_time", row, 1,
                         field_type="time", placeholder="HH:MM")
        row += 1
        
        # Number of passengers
        self.create_spinbox_field(fields_frame, "Number of Passengers", "passengers", row, 0,
                                 from_=1, to=9)
        
        # Flight class
        self.create_combobox_field(fields_frame, "Class", "flight_class", row, 1,
                                  values=['economy', 'business', 'first'])
        row += 1
        
        # Special requests (spans full width)
        special_frame = ttk.Frame(fields_frame)
        special_frame.grid(row=row, column=0, columnspan=2, sticky='ew', pady=10)
        
        special_label = ttk.Label(special_frame, text="Special Requests (Optional)")
        special_label.pack(anchor=tk.W)
        
        special_text = tk.Text(special_frame, height=3, wrap=tk.WORD)
        special_text.pack(fill=tk.X, pady=(5, 0))
        special_text.bind('<KeyRelease>', lambda e: self.form_vars['special_requests'].set(special_text.get(1.0, tk.END).strip()))
    
    def create_field(self, parent, label_text, var_name, row, col, field_type="text", placeholder=""):
        field_frame = ttk.Frame(parent)
        field_frame.grid(row=row, column=col, sticky='ew', padx=5, pady=10)
        
        label = ttk.Label(field_frame, text=label_text)
        label.pack(anchor=tk.W)
        
        if field_type == "date":
            entry = ttk.Entry(field_frame, textvariable=self.form_vars[var_name])
            entry.pack(fill=tk.X, pady=(5, 0))
            # Add placeholder text for date format
            entry.insert(0, "YYYY-MM-DD")
            entry.bind('<FocusIn>', lambda e: self.clear_placeholder(e, "YYYY-MM-DD"))
        elif field_type == "time":
            entry = ttk.Entry(field_frame, textvariable=self.form_vars[var_name])
            entry.pack(fill=tk.X, pady=(5, 0))
            entry.insert(0, "HH:MM")
            entry.bind('<FocusIn>', lambda e: self.clear_placeholder(e, "HH:MM"))
        else:
            entry = ttk.Entry(field_frame, textvariable=self.form_vars[var_name])
            entry.pack(fill=tk.X, pady=(5, 0))
            if placeholder:
                entry.insert(0, placeholder)
                entry.bind('<FocusIn>', lambda e: self.clear_placeholder(e, placeholder))
    
    def create_combobox_field(self, parent, label_text, var_name, row, col, values, placeholder=""):
        field_frame = ttk.Frame(parent)
        field_frame.grid(row=row, column=col, sticky='ew', padx=5, pady=10)
        
        label = ttk.Label(field_frame, text=label_text)
        label.pack(anchor=tk.W)
        
        combobox = ttk.Combobox(field_frame, textvariable=self.form_vars[var_name], values=values)
        combobox.pack(fill=tk.X, pady=(5, 0))
        
        if placeholder:
            combobox.set(placeholder)
    
    def create_spinbox_field(self, parent, label_text, var_name, row, col, from_, to):
        field_frame = ttk.Frame(parent)
        field_frame.grid(row=row, column=col, sticky='ew', padx=5, pady=10)
        
        label = ttk.Label(field_frame, text=label_text)
        label.pack(anchor=tk.W)
        
        spinbox = ttk.Spinbox(field_frame, from_=from_, to=to, textvariable=self.form_vars[var_name])
        spinbox.pack(fill=tk.X, pady=(5, 0))
    
    def clear_placeholder(self, event, placeholder):
        entry = event.widget
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
    
    def handle_submit(self):
        # Validate required fields
        required_fields = [
            'passenger_name', 'email', 'departure', 'arrival', 
            'departure_date', 'departure_time'
        ]
        
        for field in required_fields:
            value = self.form_vars[field].get().strip()
            if not value or value in ["Full name as on ID", "your.email@example.com", 
                                     "e.g., New York (JFK)", "e.g., Los Angeles (LAX)",
                                     "YYYY-MM-DD", "HH:MM"]:
                messagebox.showerror("Error", f"Please fill in the {field.replace('_', ' ')} field.")
                return
        
        # Prepare reservation data
        reservation_data = {
            'passenger_name': self.form_vars['passenger_name'].get().strip(),
            'email': self.form_vars['email'].get().strip(),
            'departure': self.form_vars['departure'].get().strip(),
            'arrival': self.form_vars['arrival'].get().strip(),
            'departure_date': self.form_vars['departure_date'].get().strip(),
            'departure_time': self.form_vars['departure_time'].get().strip(),
            'passengers': self.form_vars['passengers'].get(),
            'flight_class': self.form_vars['flight_class'].get(),
            'special_requests': self.form_vars['special_requests'].get().strip()
        }
        
        # Call the callback
        self.on_add_reservation(reservation_data)
        
        # Clear form
        self.clear_form()
    
    def clear_form(self):
        for var_name, var in self.form_vars.items():
            if var_name == 'passengers':
                var.set(1)
            elif var_name == 'flight_class':
                var.set('economy')
            else:
                var.set('')
    
    def show(self):
        if self.frame:
            self.frame.pack(fill=tk.BOTH, expand=True)
    
    def hide(self):
        if self.frame:
            self.frame.pack_forget()