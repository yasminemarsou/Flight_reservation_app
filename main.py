
import tkinter as tk
from tkinter import ttk
import time
from datetime import datetime
from models.reservation import Reservation
from data.sample_data import sample_reservations
from ui.home_page import HomePage
from ui.booking_form import BookingForm
from ui.reservations_manager import ReservationsManager

class FlightReservationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Flight Reservations")
        self.root.geometry("1000x700")
        self.root.configure(bg="#ffffff")
        
        # Data storage
        self.reservations = sample_reservations.copy()
        
        # Current page
        self.current_page = 'home'
        
        # Setup UI
        self.setup_ui()
        self.show_page('home')
    def setup_ui(self):
        # Main container
        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        self.header_frame = ttk.Frame(self.main_frame)
        self.header_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Title
        title_label = ttk.Label(
            self.header_frame, 
            text="View Reservations", 
            font=('Arial', 18, 'bold')
        )
        title_label.pack(anchor=tk.W)
        
        # Navigation
        self.nav_frame = ttk.Frame(self.header_frame)
        self.nav_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.nav_buttons = {}
        nav_items = [
            ('home', 'Home'),
            ('book', 'Book a Flight'),
            ('manage', 'View Reservations')
        ]
        for page_id, label in nav_items:
            btn = ttk.Button(
                self.nav_frame,
                text=label,
                command=lambda p=page_id: self.show_page(p)
            )
            btn.pack(side=tk.LEFT, padx=(0, 10))
            self.nav_buttons[page_id] = btn
        
        # Content area
        self.content_frame = ttk.Frame(self.main_frame)
        self.content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Pages
        self.pages = {}
        self.init_pages()

    def init_pages(self):
        # Home page
        self.pages['home'] = HomePage(
            self.content_frame, 
            self.reservations, 
            self.show_page
        )
        
        # Booking form
        self.pages['book'] = BookingForm(
            self.content_frame,
            self.add_reservation
        )
        
        # Reservations manager
        self.pages['manage'] = ReservationsManager(
            self.content_frame,
            self.reservations,
            self.update_reservation,
            self.delete_reservation
        )
    def show_page(self, page_id):
        # Hide all pages
        for page in self.pages.values():
            page.hide()
        
        # Show selected page
        if page_id in self.pages:
            self.pages[page_id].show()
            self.current_page = page_id
            
            # Update navigation button styles
            for btn_id, btn in self.nav_buttons.items():
                if btn_id == page_id:
                    btn.configure(style='Accent.TButton')
                else:
                    btn.configure(style='TButton')
    def add_reservation(self, reservation_data):
        new_reservation = Reservation(
            id=str(int(time.time())),
            **reservation_data
        )
        self.reservations.append(new_reservation)
        
        # Refresh pages
        self.refresh_pages()
        
        # Show success message
        self.show_message("Flight booked successfully!")
    def update_reservation(self, reservation_id, reservation_data):
        for i, reservation in enumerate(self.reservations):
            if reservation.id == reservation_id:
                updated_reservation = Reservation(
                    id=reservation_id,
                    **reservation_data
                )
                self.reservations[i] = updated_reservation
                break
        
        self.refresh_pages()
        self.show_message("Booking updated successfully!")
    def delete_reservation(self, reservation_id):
        self.reservations = [r for r in self.reservations if r.id != reservation_id]
        self.refresh_pages()
        self.show_message("Flight booking cancelled successfully!")
    
    def refresh_pages(self):
        # Update data in all pages
        for page in self.pages.values():
            if hasattr(page, 'update_data'):
                page.update_data(self.reservations)
                
    def show_message(self, message):
        # Simple message display
        msg_window = tk.Toplevel(self.root)
        msg_window.title("Success")
        msg_window.geometry("300x100")
        msg_window.configure(bg="#ffffff")
        
        label = ttk.Label(msg_window, text=message)
        label.pack(expand=True)
        
        btn = ttk.Button(msg_window, text="OK", command=msg_window.destroy)
        btn.pack(pady=10)
        
        # Center the window
        msg_window.transient(self.root)
        msg_window.grab_set()

def main():
    root = tk.Tk()
    app = FlightReservationApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()