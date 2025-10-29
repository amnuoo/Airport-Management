# Copyright (c) 2025, ameen and contributors
# For license information, please see license.txt

# import frappe


import frappe
from frappe.query_builder import DocType, functions as fn

def execute(filters=None):
    Airline = DocType("Airline")
    Airplane = DocType("Airplane")
    Flight = DocType("Airplane Flight")
    Ticket = DocType("Airplane Ticket")

    # Step 1: Get all airlines (to include those with 0 revenue)
    airlines = frappe.get_all("Airline", pluck="name")

    # Step 2: Calculate revenue per airline (join through Flight → Airplane)
    revenue_data = (
        frappe.qb.from_(Ticket)
        .join(Flight)
        .on(Ticket.flight == Flight.name)
        .join(Airplane)
        .on(Flight.airplane == Airplane.name)
        .join(Airline)
        .on(Airplane.airline == Airline.name)
        .select(Airline.name.as_("airline"), fn.Sum(Ticket.total_amount).as_("revenue"))
        .where(Ticket.docstatus == 1)
        .groupby(Airline.name)
    ).run(as_dict=True)

    # Step 3: Map airline → revenue
    revenue_map = {r["airline"]: r["revenue"] for r in revenue_data}

    # Step 4: Combine with all airlines to include zeros
    data, total_revenue = [], 0
    for airline in airlines:
        revenue = revenue_map.get(airline, 0) or 0
        total_revenue += revenue
        data.append({"airline": airline, "revenue": revenue})

    # Step 5: Columns
    columns = [
        {"label": "Airline", "fieldname": "airline", "fieldtype": "Link", "options": "Airline", "width": 200},
        {"label": "Revenue", "fieldname": "revenue", "fieldtype": "Currency", "width": 150},
    ]

    # Step 6: Donut chart
    chart = {
        "data": {
            "labels": [d["airline"] for d in data],
            "datasets": [{"values": [d["revenue"] for d in data]}],
        },
        "type": "donut",
        "height": 300,
    }

    # Step 7: Summary
    summary = [{"label": "Total Revenue", "value": total_revenue, "indicator": "Green"}]

    # Step 8: Return everything
    return columns, data, None, chart, summary
