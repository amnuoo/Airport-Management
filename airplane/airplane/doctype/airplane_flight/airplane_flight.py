import frappe
from frappe.website.website_generator import WebsiteGenerator

class AirplaneFlight(WebsiteGenerator):
    website = frappe._dict(
        condition_field="is_published",
        page_title_field="name",
        template="airplane/doctype/airplane_flight/templates/airplane_flight.html"
    )
