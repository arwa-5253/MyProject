MyProject – Django Stripe Payment Demo

Author: Arwa Azad

Tech Stack: Django, Python, Stripe (Test Mode), HTML, CSS


Status: Functional (PostgreSQL setup was attempted but not connected due to environment issues)

Project Overview
This is a Django web application demonstrating a simple e-commerce flow with fixed products. Users can:
* View three pre-defined products
* Enter quantities and click Buy
* Make test payments using Stripe (Checkout)
* See their Paid Orders displayed on the same page
  
Features Implemented
* Stripe Payment Integration (Test Mode) 
* Order Display after Payment 
* Cancel Payment Option 
* Single-page UX Flow 
* Basic Styling / Decorative Success & Cancel Messages
* minimal bootstrap styling

Features Not Implemented
* PostgreSQL Database connection couldn’t be completed due to environment errors 

python manage.py runserver
Open browser at http://127.0.0.1:8000/

Notes
* All payments are in Stripe Test Mode; no real transactions occur.
* Orders are stored in Django memory (not in PostgreSQL) due to setup limitations.
* Designed for demo purposes only (assignment/project submission).
