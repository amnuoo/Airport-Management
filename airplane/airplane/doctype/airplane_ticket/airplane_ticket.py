# Copyright (c) 2025, ameen and contributors
# For license information, please see license.txt

#import frappe
import frappe
from frappe.model.document import Document

class AirplaneTicket(Document):
    def before_insert(self):
        self.validate_capacity_limit()

    def validate_capacity_limit(self):
        # Get the linked Airplane Flight
        if not self.flight:
            return

        # Fetch the airplane linked to this flight
        flight_doc = frappe.get_doc("Airplane Flight", self.flight)
        airplane = flight_doc.airplane

        if not airplane:
            return

        # Get the airplane's capacity
        capacity = frappe.db.get_value("Airplane", airplane, "capacity")

        # Count how many tickets already exist for this flight
        booked_tickets = frappe.db.count("Airplane Ticket", {"flight": self.flight})

        # Check if adding this ticket exceeds capacity
        if booked_tickets >= capacity:
            frappe.throw(
                f"Cannot create new ticket — Flight {self.flight} has reached full capacity ({capacity} seats)."
            )
