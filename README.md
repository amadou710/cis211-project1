# Project #1: AI-assisted learning portfolio

This Streamlit portfolio presents fictional software developer Steve Brown and two
earlier coursework labs. The Event Planner is a fictional calculator that quotes
refreshments and a room fee; it does not book an event, take payment, or save records.

## Pages
- Home: introduction, skills, and profile.
- Coursework: summaries of Lab 2 and Lab 4.
- Event Planner: bounded attendance, package, room, and budget controls with live totals,
  a quote table, and an optional two-component chart.

## Run in a Python-enabled Codespace
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```
Use the forwarded port 8501 to preview. Run the calculation checks in another terminal:
```sh
python -m unittest -v test_planner.py
```
