"""Project #1 calculation module. Complete the two functions; keep their names.
The functions work with valid inputs from the bounded app controls.
Do not import Streamlit into this file. Keep PROJECT_SPEC.md and test_planner.py unchanged.
"""
REFRESHMENT_PRICES = {"Basic": 2.00, "Standard": 3.50, "Premium": 5.00}
ROOM_FEES = {"Campus room": 0.00, "Community room": 40.00}


def calculate_event_cost(attendees, package, room):
    """Return a dictionary with subtotal, discount, room_fee, and total.

    Valid inputs: attendees is an integer from 1 through 200; package and room
    are keys in the supplied dictionaries. See PROJECT_SPEC.md for the rules.
    """
    # The subtotal is based on attendance, while the room fee is always a flat fee.
    unit_price = REFRESHMENT_PRICES[package]
    subtotal = round(attendees * unit_price, 2)

    # The discount threshold is the attendee count, not the subtotal amount.
    discount = round(subtotal * 0.10, 2) if attendees >= 50 else 0.00
    room_fee = ROOM_FEES[room]
    total = round(subtotal - discount + room_fee, 2)

    return {
        "subtotal": subtotal,
        "discount": discount,
        "room_fee": room_fee,
        "total": total,
    }


def budget_balance(budget, total):
    """Return the budget minus the total, rounded to two decimal places."""
    # Keeping this calculation separate makes the budget status easy to test.
    return round(budget - total, 2)
