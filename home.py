
import tkinter as tk
from tkinter import ttk
from datetime import datetime, date

class HomePage:
    def __init__(self, parent, reservations, on_page_change):
        self.parent = parent
        self.reservations = reservations
        self.on_page_change = on_page_change
        self.frame = None
        self.create_widgets()
    
    def create_widgets(self):
        self.frame = ttk.Frame(self.parent)
        
        # Title and description
        title_label = ttk.Label(
            self.frame, 
            text="Flight Reservation System", 
            font=('Arial', 16, 'bold')
        )
        title_label.pack(pady=(0, 5))
        
        desc_label = ttk.Label(
            self.frame, 
            text="Manage your flight bookings with ease",
            font=('Arial', 10)
        )
        desc_label.pack(pady=(0, 20))
        
        # Statistics cards
        self.create_statistics()
        
        # Quick actions and upcoming flights
        self.create_bottom_section()
        
        self.update_statistics()
    
    def create_statistics(self):
        stats_frame = ttk.Frame(self.frame)
        stats_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Configure grid weights
        for i in range(3):
            stats_frame.grid_columnconfigure(i, weight=1)
        
        # Total bookings card
        self.total_bookings_card = self.create_stat_card(
            stats_frame, "Total Bookings", "0", "Active flight bookings in system", 0
        )
        
        # Total passengers card
        self.total_passengers_card = self.create_stat_card(
            stats_frame, "Total Passengers", "0", "Passengers across all bookings", 1
        )
        
        # Departing today card
        self.departing_today_card = self.create_stat_card(
            stats_frame, "Departing Today", "0", "Flights departing today", 2
        )
    
    def create_stat_card(self, parent, title, value, description, column):
        card_frame = ttk.LabelFrame(parent, text=title, padding=15)
        card_frame.grid(row=0, column=column, padx=10, pady=5, sticky='ew')
        
        value_label = ttk.Label(
            card_frame, 
            text=value, 
            font=('Arial', 24, 'bold')
        )
        value_label.pack()
        
        desc_label = ttk.Label(
            card_frame, 
            text=description,
            font=('Arial', 8),
            foreground='gray'
        )
        desc_label.pack()
        
        return value_label
    
    def create_bottom_section(self):
        bottom_frame = ttk.Frame(self.frame)
        bottom_frame.pack(fill=tk.BOTH, expand=True)
        
        # Configure grid
        bottom_frame.grid_columnconfigure(0, weight=1)
        bottom_frame.grid_columnconfigure(1, weight=1)
        
        # Quick actions
        actions_frame = ttk.LabelFrame(bottom_frame, text="Quick Actions", padding=15)
        actions_frame.grid(row=0, column=0, padx=(0, 10), pady=5, sticky='nsew')
        
        book_btn = ttk.Button(
            actions_frame,
            text="✈ Book New Flight",
            command=lambda: self.on_page_change('book'),
            width=25
        )
        book_btn.pack(pady=5, fill=tk.X)
        
        manage_btn = ttk.Button(
            actions_frame,
            text="📋 Manage Flight Bookings",
            command=lambda: self.on_page_change('manage'),
            width=25
        )
        manage_btn.pack(pady=5, fill=tk.X)
        
        # Upcoming flights
        self.upcoming_frame = ttk.LabelFrame(bottom_frame, text="Upcoming Flights", padding=15)
        self.upcoming_frame.grid(row=0, column=1, padx=(10, 0), pady=5, sticky='nsew')
        
        self.update_upcoming_flights()
    
    def update_upcoming_flights(self):
        # Clear existing widgets
        for widget in self.upcoming_frame.winfo_children():
            if not isinstance(widget, ttk.Label) or widget.cget('text') != 'Upcoming Flights':
                widget.destroy()
        
        # Get upcoming flights
        today = date.today()
        upcoming = [
            r for r in self.reservations 
            if datetime.strptime(r.departure_date, '%Y-%m-%d').date() >= today
        ]
        upcoming.sort(key=lambda x: x.departure_date)
        upcoming = upcoming[:5]  # Next 5 flights
        
        if not upcoming:
            no_flights_label = ttk.Label(
                self.upcoming_frame,
                text="No upcoming flights",
                foreground='gray'
            )
            no_flights_label.pack()
        else:
            for reservation in upcoming:
                flight_frame = ttk.Frame(self.upcoming_frame)
                flight_frame.pack(fill=tk.X, pady=2)
                
                name_label = ttk.Label(
                    flight_frame,
                    text=reservation.passenger_name,
                    font=('Arial', 10, 'bold')
                )
                name_label.pack(anchor=tk.W)
                
                route_label = ttk.Label(
                    flight_frame,
                    text=f"{reservation.departure} → {reservation.arrival}",
                    font=('Arial', 9)
                )
                route_label.pack(anchor=tk.W)
                
                details_label = ttk.Label(
                    flight_frame,
                    text=f"{reservation.departure_date} at {reservation.departure_time} • {reservation.passengers} passengers • {reservation.flight_class}",
                    font=('Arial', 8),
                    foreground='gray'
                )
                details_label.pack(anchor=tk.W)
                
                # Separator
                ttk.Separator(self.upcoming_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=5)
    
    def update_statistics(self):
        total_bookings = len(self.reservations)
        total_passengers = sum(r.passengers for r in self.reservations)
        today_str = date.today().strftime('%Y-%m-%d')
        departing_today = len([r for r in self.reservations if r.departure_date == today_str])
        
        self.total_bookings_card.configure(text=str(total_bookings))
        self.total_passengers_card.configure(text=str(total_passengers))
        self.departing_today_card.configure(text=str(departing_today))
    
    def update_data(self, reservations):
        self.reservations = reservations
        self.update_statistics()
        self.update_upcoming_flights()
    
    def show(self):
        if self.frame:
            self.frame.pack(fill=tk.BOTH, expand=True)
            self.update_data(self.reservations)
    
    def hide(self):
        if self.frame:
            self.frame.pack_forget()