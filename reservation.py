
import tkinter as tk
from tkinter import ttk, messagebox
from data.sample_data import popular_cities

class ReservationsManager:
    def __init__(self, parent, reservations, on_update_reservation, on_delete_reservation):
        self.parent = parent
        self.reservations = reservations
        self.on_update_reservation = on_update_reservation
        self.on_delete_reservation = on_delete_reservation
        self.frame = None
        self.edit_window = None
        self.create_widgets()
    
    def create_widgets(self):
        self.frame = ttk.Frame(self.parent)
        
        # Header
        header_frame = ttk.LabelFrame(self.frame, text="Manage Flight Bookings", padding=15)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        desc_label = ttk.Label(
            header_frame,
            text="View, update, or cancel existing flight bookings"
        )
        desc_label.pack(anchor=tk.W)
        
        # Scrollable content area
        self.create_scrollable_area()
        
        # Update display
        self.update_reservations_display()
    
    def create_scrollable_area(self):
        # Canvas and scrollbar for scrolling
        canvas = tk.Canvas(self.frame, bg='white')
        scrollbar = ttk.Scrollbar(self.frame, orient=tk.VERTICAL, command=canvas.yview)
        self.scrollable_frame = ttk.Frame(canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind mousewheel to canvas
        canvas.bind("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
    
    def update_reservations_display(self):
        # Clear existing widgets
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        if not self.reservations:
            no_reservations_label = ttk.Label(
                self.scrollable_frame,
                text="No flight bookings found. Book your first flight!",
                font=('Arial', 12)
            )
            no_reservations_label.pack(expand=True, pady=50)
        else:
            for reservation in self.reservations:
                self.create_reservation_card(reservation)
    
    def create_reservation_card(self, reservation):
        # Card frame
        card_frame = ttk.LabelFrame(self.scrollable_frame, padding=15)
        card_frame.pack(fill=tk.X, pady=10, padx=10)
        
        # Main content frame
        content_frame = ttk.Frame(card_frame)
        content_frame.pack(fill=tk.X)
        content_frame.grid_columnconfigure(0, weight=1)
        
        # Header with name and badges
        header_frame = ttk.Frame(content_frame)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        name_label = ttk.Label(
            header_frame,
            text=reservation.passenger_name,
            font=('Arial', 12, 'bold')
        )
        name_label.pack(side=tk.LEFT)
        
        passengers_badge = ttk.Label(
            header_frame,
            text=f"{reservation.passengers} passengers",
            background='lightgray',
            padding=5
        )
        passengers_badge.pack(side=tk.LEFT, padx=10)
        
        class_badge = ttk.Label(
            header_frame,
            text=reservation.flight_class.title(),
            background=self.get_class_color(reservation.flight_class),
            padding=5
        )
        class_badge.pack(side=tk.LEFT)
        
        # Email
        email_label = ttk.Label(
            content_frame,
            text=reservation.email,
            foreground='gray'
        )
        email_label.pack(anchor=tk.W)
        
        # Route
        route_frame = ttk.Frame(content_frame)
        route_frame.pack(fill=tk.X, pady=5)
        
        route_label = ttk.Label(
            route_frame,
            text=f"{reservation.departure} → {reservation.arrival}",
            font=('Arial', 11, 'bold')
        )
        route_label.pack(anchor=tk.W)
        
        # Departure info
        departure_label = ttk.Label(
            content_frame,
            text=f"✈ Departure: {reservation.departure_date} at {reservation.departure_time}",
            font=('Arial', 10)
        )
        departure_label.pack(anchor=tk.W, pady=2)
        
        # Special requests
        if reservation.special_requests:
            special_label = ttk.Label(
                content_frame,
                text=f"Special Requests: {reservation.special_requests}",
                font=('Arial', 10)
            )
            special_label.pack(anchor=tk.W, pady=2)
        
        # Action buttons
        button_frame = ttk.Frame(content_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        update_btn = ttk.Button(
            button_frame,
            text="Update",
            command=lambda r=reservation: self.open_edit_dialog(r)
        )
        update_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        cancel_btn = ttk.Button(
            button_frame,
            text="Cancel",
            command=lambda r=reservation: self.confirm_delete(r)
        )
        cancel_btn.pack(side=tk.RIGHT)
    
    def get_class_color(self, flight_class):
        colors = {
            'first': '#FEF3C7',
            'business': '#DBEAFE',
            'economy': '#F3F4F6'
        }
        return colors.get(flight_class, '#F3F4F6')
    
    def open_edit_dialog(self, reservation):
        if self.edit_window:
            self.edit_window.destroy()
        
        self.edit_window = tk.Toplevel(self.parent)
        self.edit_window.title("Update Flight Booking")
        self.edit_window.geometry("600x500")
        self.edit_window.configure(bg='white')
        
        # Make window modal
        self.edit_window.transient(self.parent)
        self.edit_window.grab_set()
        
        # Header
        header_label = ttk.Label(
            self.edit_window,
            text="Update Flight Booking",
            font=('Arial', 14, 'bold')
        )
        header_label.pack(pady=20)
        
        desc_label = ttk.Label(
            self.edit_window,
            text="Make changes to the flight booking details below."
        )
        desc_label.pack()
        
        # Form frame
        form_frame = ttk.Frame(self.edit_window)
        form_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Create edit form
        self.create_edit_form(form_frame, reservation)
    
    def create_edit_form(self, parent, reservation):
        # Form variables
        self.edit_vars = {
            'passenger_name': tk.StringVar(value=reservation.passenger_name),
            'email': tk.StringVar(value=reservation.email),
            'departure': tk.StringVar(value=reservation.departure),
            'arrival': tk.StringVar(value=reservation.arrival),
            'departure_date': tk.StringVar(value=reservation.departure_date),
            'departure_time': tk.StringVar(value=reservation.departure_time),
            'passengers': tk.IntVar(value=reservation.passengers),
            'flight_class': tk.StringVar(value=reservation.flight_class),
            'special_requests': tk.StringVar(value=reservation.special_requests)
        }
        
        # Grid layout
        form_content = ttk.Frame(parent)
        form_content.pack(fill=tk.BOTH, expand=True)
        form_content.grid_columnconfigure(0, weight=1)
        form_content.grid_columnconfigure(1, weight=1)
        
        row = 0
        
        # Passenger name and email
        self.create_edit_field(form_content, "Passenger Name", "passenger_name", row, 0)
        self.create_edit_field(form_content, "Email", "email", row, 1)
        row += 1
        
        # Departure and arrival
        self.create_edit_combobox(form_content, "Departure City", "departure", row, 0, popular_cities)
        self.create_edit_combobox(form_content, "Arrival City", "arrival", row, 1, popular_cities)
        row += 1
        
        # Date and time
        self.create_edit_field(form_content, "Departure Date", "departure_date", row, 0)
        self.create_edit_field(form_content, "Departure Time", "departure_time", row, 1)
        row += 1
        
        # Passengers and class
        self.create_edit_spinbox(form_content, "Passengers", "passengers", row, 0, 1, 9)
        self.create_edit_combobox(form_content, "Class", "flight_class", row, 1, ['economy', 'business', 'first'])
        row += 1
        
        # Special requests (full width)
        special_frame = ttk.Frame(form_content)
        special_frame.grid(row=row, column=0, columnspan=2, sticky='ew', pady=10)
        
        special_label = ttk.Label(special_frame, text="Special Requests")
        special_label.pack(anchor=tk.W)
        
        special_text = tk.Text(special_frame, height=3, wrap=tk.WORD)
        special_text.pack(fill=tk.X, pady=(5, 0))
        special_text.insert(1.0, reservation.special_requests)
        special_text.bind('<KeyRelease>', 
                         lambda e: self.edit_vars['special_requests'].set(special_text.get(1.0, tk.END).strip()))
        
        # Buttons
        button_frame = ttk.Frame(form_content)
        button_frame.grid(row=row+1, column=0, columnspan=2, sticky='ew', pady=20)
        
        cancel_btn = ttk.Button(
            button_frame,
            text="Cancel",
            command=self.edit_window.destroy
        )
        cancel_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        save_btn = ttk.Button(
            button_frame,
            text="Update Booking",
            command=lambda: self.save_edit(reservation.id)
        )
        save_btn.pack(side=tk.RIGHT)
    
    def create_edit_field(self, parent, label_text, var_name, row, col):
        field_frame = ttk.Frame(parent)
        field_frame.grid(row=row, column=col, sticky='ew', padx=5, pady=10)
        
        label = ttk.Label(field_frame, text=label_text)
        label.pack(anchor=tk.W)
        
        entry = ttk.Entry(field_frame, textvariable=self.edit_vars[var_name])
        entry.pack(fill=tk.X, pady=(5, 0))
    
    def create_edit_combobox(self, parent, label_text, var_name, row, col, values):
        field_frame = ttk.Frame(parent)
        field_frame.grid(row=row, column=col, sticky='ew', padx=5, pady=10)
        
        label = ttk.Label(field_frame, text=label_text)
        label.pack(anchor=tk.W)
        
        combobox = ttk.Combobox(field_frame, textvariable=self.edit_vars[var_name], values=values)
        combobox.pack(fill=tk.X, pady=(5, 0))
    
    def create_edit_spinbox(self, parent, label_text, var_name, row, col, from_, to):
        field_frame = ttk.Frame(parent)
        field_frame.grid(row=row, column=col, sticky='ew', padx=5, pady=10)
        
        label = ttk.Label(field_frame, text=label_text)
        label.pack(anchor=tk.W)
        
        spinbox = ttk.Spinbox(field_frame, from_=from_, to=to, textvariable=self.edit_vars[var_name])
        spinbox.pack(fill=tk.X, pady=(5, 0))
    
    def save_edit(self, reservation_id):
        # Prepare updated data
        updated_data = {
            'passenger_name': self.edit_vars['passenger_name'].get().strip(),
            'email': self.edit_vars['email'].get().strip(),
            'departure': self.edit_vars['departure'].get().strip(),
            'arrival': self.edit_vars['arrival'].get().strip(),
            'departure_date': self.edit_vars['departure_date'].get().strip(),
            'departure_time': self.edit_vars['departure_time'].get().strip(),
            'passengers': self.edit_vars['passengers'].get(),
            'flight_class': self.edit_vars['flight_class'].get(),
            'special_requests': self.edit_vars['special_requests'].get().strip()
        }
        
        # Validate required fields
        required_fields = ['passenger_name', 'email', 'departure', 'arrival', 'departure_date', 'departure_time']
        for field in required_fields:
            if not updated_data[field]:
                messagebox.showerror("Error", f"Please fill in the {field.replace('_', ' ')} field.")
                return
        
        # Update reservation
        self.on_update_reservation(reservation_id, updated_data)
        
        # Close edit window
        self.edit_window.destroy()
    
    def confirm_delete(self, reservation):
        result = messagebox.askyesno(
            "Confirm Cancellation",
            f"Are you sure you want to cancel the flight booking for {reservation.passenger_name}?\n\nThis action cannot be undone."
        )
        
        if result:
            self.on_delete_reservation(reservation.id)
    
    def update_data(self, reservations):
        self.reservations = reservations
        self.update_reservations_display()
    
    def show(self):
        if self.frame:
            self.frame.pack(fill=tk.BOTH, expand=True)
            self.update_reservations_display()
    
    def hide(self):
        if self.frame:
            self.frame.pack_forget()