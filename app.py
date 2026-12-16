"""CIS 211 Project #1: AI-assisted portfolio. Supplied navigation starter.
Run with: python -m streamlit run app.py
Keep the three navigation entries and the two function interfaces in planner.py.
"""
import streamlit as st
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="Learning Portfolio", layout="centered")


def home_page():
    st.title("Learning Portfolio")
    st.subheader("Steve Brown")
    st.write(
        "I am Steve Brown, a fictional software developer based in a fictional "
        "campus community. I build clear, useful Python applications and enjoy "
        "turning classroom problems into approachable interactive experiences. "
        "My portfolio highlights practical web tools, thoughtful data "
        "presentation, and reliable calculation logic. I am available for small "
        "freelance projects that need straightforward Python development or "
        "Streamlit interfaces."
    )

    st.subheader("Skills")
    skills = ["Python", "Streamlit", "Data visualization", "Problem solving", "Git"]
    for skill in skills:
        st.write(f"- {skill}")

    st.subheader("Profile")
    profile = {
        "Role": "Software Developer",
        "Primary language": "Python",
        "Availability": "Freelance projects",
    }
    for label, value in profile.items():
        st.write(f"{label}: {value}")


def coursework_page():
    st.title("Coursework Showcase")
    st.subheader("Lab 4: Campus Gaming Club")
    st.write(
        "This lab built an interactive Streamlit web page for a fictional campus gaming club."
        " It used Python dictionaries and lists to organize club details and activity information."
        " Markdown formatting made headings, schedules, and descriptions easier to present."
        " I learned how to convert structured Python data into a dynamic, readable user experience."
    )

    st.subheader("Lab 2: Event Order Calculator")
    st.write(
        "This lab built an interactive Streamlit order calculator that helped create a dynamic quote."
        " Sidebar controls collected the attendee, package, and budget choices."
        " Python pricing, discount logic, multi-column summaries, and data visualizations showed how inputs changed the final estimate."
        " I learned how to connect widgets to calculations and present the result clearly."
    )


def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption("Fictional estimate only. No bookings, payments, or records are saved by this app.")

    attendees = st.number_input("Attendees", min_value=1, max_value=200, value=1, step=1)
    package = st.selectbox("Refreshment package", list(REFRESHMENT_PRICES.keys()))
    room = st.selectbox("Room", list(ROOM_FEES.keys()))
    budget = st.number_input(
        "Budget ($)",
        min_value=0.00,
        max_value=2000.00,
        value=100.00,
        step=0.01,
        format="%.2f",
    )
    show_chart = st.checkbox("Show cost chart")

    # Both calculations run on every committed widget change; no calculate button is needed.
    costs = calculate_event_cost(attendees, package, room)
    remaining = budget_balance(budget, costs["total"])

    st.subheader("Quote")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Refreshment subtotal", f"${costs['subtotal']:.2f}")
    col2.metric("Refreshment discount", f"${costs['discount']:.2f}")
    col3.metric("Room fee", f"${costs['room_fee']:.2f}")
    col4.metric("Total", f"${costs['total']:.2f}")

    st.metric("Remaining budget", f"${remaining:.2f}")
    if remaining >= 0:
        status = "Within budget"
        if remaining == 0:
            status += " - exactly enough money"
        st.success(status)
    else:
        st.error("Over budget")

    with st.expander("How this is calculated"):
        # Each line shows only the operation used for that quote amount.
        st.write(
            f"Subtotal = {attendees} attendees × "
            f"${REFRESHMENT_PRICES[package]:.2f} per attendee"
        )
        if attendees >= 50:
            st.write(f"Discount = ${costs['subtotal']:.2f} × 10%")
        else:
            st.write("Discount = $0.00 (fewer than 50 attendees)")
        st.write(f"Room fee = ${costs['room_fee']:.2f} fixed fee")
        st.write(
            f"Total = ${costs['subtotal']:.2f} - "
            f"${costs['discount']:.2f} + ${costs['room_fee']:.2f}"
        )
        st.write(f"Remaining budget = ${budget:.2f} - ${costs['total']:.2f}")

    # The table has only the two bill components, and refreshments reflect the discount.
    refreshment_cost = round(costs["subtotal"] - costs["discount"], 2)
    quote_table = [
        {"Cost component": "Refreshments after discount", "Amount": refreshment_cost},
        {"Cost component": "Room fee", "Amount": costs["room_fee"]},
    ]
    st.table(quote_table)

    if show_chart:
        st.bar_chart(
            quote_table,
            x="Cost component",
            y="Amount",
        )


# Supplied navigation: these three callbacks are the app's three pages.
# You may change page content, but do not replace this with another framework.
nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
