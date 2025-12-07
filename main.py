# Online Library Platform by Sabina
# -------------------------------------------------------------
# This application provides a simple online library platform    
# with a Flask backend and a Tkinter frontend. Users can view, add, delete, and search for books in the library.
# -------------------------------------------------------------

import json
import threading
import os
from flask import Flask, request, jsonify
from tkinter import *
from tkinter import ttk, messagebox
import requests

# ----------------------
# Configuration
# ----------------------
DATA_FILE = 'media.jsons'  # persistent storage file
HOST = '127.0.0.1'        # backend host
PORT = 5000               # backend port

# ----------------------
# Initial media list 
# ----------------------
INITIAL_MEDIA = {
    "medien": [
        {"name": "Madonna in a Fur Coat", "kategorie": "Buch", "autor": "Sabahattin Ali", "erscheinungsdatum": "1943", "summary": ""},
        {"name": "The Devil Within", "kategorie": "Buch", "autor": "Sabahattin Ali", "erscheinungsdatum": "1940", "summary": ""},
        {"name": "Notes from Underground", "kategorie": "Buch", "autor": "Fyodor Dostoevsky", "erscheinungsdatum": "1864", "summary": ""},
        {"name": "Milk and honey", "kategorie": "Buch", "autor": "Rupi Kaur", "erscheinungsdatum": "2014", "summary": ""},
        {"name": "Crime and Punishment", "kategorie": "Buch", "autor": "Fyodor Dostoevsky", "erscheinungsdatum": "1866", "summary": ""},
        {"name": "White Nights", "kategorie": "Buch", "autor": "Fyodor Dostoevsky", "erscheinungsdatum": "1848", "summary": ""},
        {"name": "Letters to Milena", "kategorie": "Buch", "autor": "Franz Kafka", "erscheinungsdatum": "1952", "summary": ""},
        {"name": "The Metamorphosis", "kategorie": "Buch", "autor": "Franz Kafka", "erscheinungsdatum": "1915", "summary": ""},
        {"name": "The First Man", "kategorie": "Buch", "autor": "Albert Camus", "erscheinungsdatum": "1994", "summary": ""},
        {"name": "The Stranger", "kategorie": "Buch", "autor": "Albert Camus", "erscheinungsdatum": "1942", "summary": ""},
        {"name": "On Truth and Lies in a Nonmoral Sense", "kategorie": "Buch", "autor": "Friedrich Nietzsche", "erscheinungsdatum": "1896", "summary": ""},
        {"name": "Beyond Good and Evil", "kategorie": "Buch", "autor": "Friedrich Nietzsche", "erscheinungsdatum": "1886", "summary": ""},
        {"name": "The Idiot", "kategorie": "Buch", "autor": "Fyodor Dostoevsky", "erscheinungsdatum": "1869", "summary": ""},
        {"name": "No Longer Human", "kategorie": "Buch", "autor": "Osamu Dazai", "erscheinungsdatum": "1948", "summary": ""},
        {"name": "Kokoro", "kategorie": "Buch", "autor": "Natsume Sōseki", "erscheinungsdatum": "1914", "summary": ""},
        {"name": "I Am a Cat", "kategorie": "Buch", "autor": "Natsume Sōseki", "erscheinungsdatum": "1906", "summary": ""},
        {"name": "Pachinko", "kategorie": "Buch", "autor": "Min Jin Lee", "erscheinungsdatum": "2017", "summary": ""},
        {"name": "The Hole", "kategorie": "Buch", "autor": "Hye-young Pyun", "erscheinungsdatum": "2020", "summary": ""},
        {"name": "I have the right to destroy myself", "kategorie": "Buch", "autor": "Kim Young-ha", "erscheinungsdatum": "1996", "summary": ""},
        {"name": "Ali and Nino", "kategorie": "Buch", "autor": "Kurban Said", "erscheinungsdatum": "1937", "summary": ""},
        {"name": "The Devil", "kategorie": "Buch", "autor": "Huseyn Javid", "erscheinungsdatum": "1924", "summary": ""},
        {"name": "The Bell Jar", "kategorie": "Buch", "autor": "Sylvia Plath", "erscheinungsdatum": "1963", "summary": ""},
        {"name": "Tulips", "kategorie": "Buch", "autor": "Sylvia Plath", "erscheinungsdatum": "1965", "summary": ""},
        {"name": "A Room of One's Own", "kategorie": "Buch", "autor": "Virginia Woolf", "erscheinungsdatum": "1929", "summary": ""},
        {"name": "Orlando: A Biography", "kategorie": "Buch", "autor": "Virginia Woolf", "erscheinungsdatum": "1928", "summary": ""}
    ]
}

# ----------------------
# Backend (Flask)
# ----------------------
app = Flask(__name__)


if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(INITIAL_MEDIA, f, ensure_ascii=False, indent=4)

# load JSON data from file
def load_media():
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

#save JSON data to file
def save_media(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

# Endpoint: return all media
@app.route('/media', methods=['GET'])
def api_list_media():
    data = load_media()
    return jsonify(data)

# Endpoint: return media by category (case-insensitive)
@app.route('/media/category/<cat>', methods=['GET'])
def api_list_by_category(cat):
    data = load_media()
    filtered = [m for m in data['medien'] if m['kategorie'].lower() == cat.lower()]
    return jsonify({"medien": filtered})

# Endpoint: search by exact name (case-insensitive)
@app.route('/media/search/<name>', methods=['GET'])
def api_search_name(name):
    data = load_media()
    result = [m for m in data['medien'] if m['name'].lower() == name.lower()]
    return jsonify({"medien": result})

# Endpoint: get a single item (by exact name)
@app.route('/media/item/<name>', methods=['GET'])
def api_get_item(name):
    data = load_media()
    for m in data['medien']:
        if m['name'].lower() == name.lower():
            return jsonify(m)
    return jsonify({"error": "Not found"}), 404

# Endpoint: add item (expects JSON body)
@app.route('/media/add', methods=['POST'])
def api_add_item():
    item = request.get_json()
    if not item:
        return jsonify({"error": "No JSON provided"}), 400
    data = load_media()
    data['medien'].append(item)
    save_media(data)
    return jsonify({"message": "Added"}), 200

# Endpoint: delete item by name
@app.route('/media/delete/<name>', methods=['DELETE'])
def api_delete_item(name):
    data = load_media()
    updated = [m for m in data['medien'] if m['name'].lower() != name.lower()]
    data['medien'] = updated
    save_media(data)
    return jsonify({"message": "Deleted"}), 200

# Start Flask in a background thread so the Tk GUI can run in the foreground
def run_flask():
    # Use threaded=True so Flask handles requests concurrently (simple dev server)
    app.run(host=HOST, port=PORT, threaded=True)

flask_thread = threading.Thread(target=run_flask, daemon=True)
flask_thread.start()

# ----------------------
# Frontend (Tkinter)
# ----------------------

# Create root window
root = Tk()
root.title("Online Library — Sabina")
root.geometry('960x640')
root.resizable(True, True)

# Modern minimalistic colors
BG = '#f7f9fb'        # page background (very light)
CARD = '#ffffff'      # card background (white)
ACCENT = '#1f6feb'    # accent blue
TEXT = '#1b1f23'      # main text color
MUTED = '#6b7280'     # muted text
BUTTON_BG = '#eef6ff' # button background

root.configure(bg=BG)

BASE_URL = f'http://{HOST}:{PORT}'  # URL to reach the backend

# ----------------------
# Helper functions to call backend
# ----------------------
import time

# fetch all media; returns list
def fetch_all():
    try:
        resp = requests.get(f"{BASE_URL}/media")
        return resp.json().get('medien', [])
    except Exception as e:
        messagebox.showerror('Error', f'Could not reach backend: {e}')
        return []

# fetch by category
def fetch_by_category(cat):
    try:
        resp = requests.get(f"{BASE_URL}/media/category/{cat}")
        return resp.json().get('medien', [])
    except Exception as e:
        messagebox.showerror('Error', f'Could not reach backend: {e}')
        return []

# search exact by name
def fetch_search(name):
    try:
        resp = requests.get(f"{BASE_URL}/media/search/{name}")
        return resp.json().get('medien', [])
    except Exception as e:
        messagebox.showerror('Error', f'Could not reach backend: {e}')
        return []

# add item via API
def api_add(item):
    try:
        resp = requests.post(f"{BASE_URL}/media/add", json=item)
        return resp.ok
    except Exception as e:
        messagebox.showerror('Error', f'Could not add item: {e}')
        return False

# delete item via API
def api_delete(name):
    try:
        resp = requests.delete(f"{BASE_URL}/media/delete/{name}")
        return resp.ok
    except Exception as e:
        messagebox.showerror('Error', f'Could not delete item: {e}')
        return False

# ----------------------
# GUI Layout
# ----------------------

# Top control frame
top_frame = Frame(root, bg=BG)
top_frame.pack(fill='x', padx=20, pady=(18, 8))

# Category label and combobox
Label(top_frame, text='Kategorie', bg=BG, fg=TEXT, font=('Inter', 11)).pack(side=LEFT)
category_var = StringVar()
category_combo = ttk.Combobox(top_frame, textvariable=category_var, state='readonly', width=16)
category_combo['values'] = ('Alle', 'Buch', 'Film', 'Magazine')
category_combo.current(0)
category_combo.pack(side=LEFT, padx=(8, 12))

# Load button
load_btn = Button(top_frame, text='Laden', bg=BUTTON_BG, fg=ACCENT, relief='flat', padx=12, command=lambda: load_category())
load_btn.pack(side=LEFT)

# Search entry and button
Label(top_frame, text='Name:', bg=BG, fg=TEXT, font=('Inter', 11)).pack(side=LEFT, padx=(20, 4))
search_entry = Entry(top_frame, width=28, relief='solid')
search_entry.pack(side=LEFT, padx=(0, 6))
search_btn = Button(top_frame, text='Suche', bg=ACCENT, fg='white', relief='flat', padx=12, command=lambda: search_book())
search_btn.pack(side=LEFT)

# Sort button, add, delete
sort_btn = Button(top_frame, text='Sort by Date ↑↓', bg=BUTTON_BG, fg=TEXT, relief='flat', padx=10, command=lambda: sort_by_date())
sort_btn.pack(side=RIGHT, padx=(8,0))

def add_and_refresh(item):
    ok = api_add(item)
    if ok:
        refresh_table()
        messagebox.showinfo('Success', 'Book added successfully')

# Add New Book button
add_btn = Button(top_frame, text='Neu', bg=ACCENT, fg='white', relief='flat', padx=12, command=lambda: add_book_window())
add_btn.pack(side=RIGHT, padx=(8,0))

# Delete selected button
delete_btn = Button(top_frame, text='Löschen', bg='#ffefef', fg='#d04444', relief='flat', padx=12, command=lambda: delete_selected())
delete_btn.pack(side=RIGHT)

# Middle frame: table card
card = Frame(root, bg=CARD, bd=0, relief='flat')
card.pack(fill='both', expand=True, padx=20, pady=(6,18))

# Treeview (table)
columns = ('Name', 'Autor', 'Datum')
table = ttk.Treeview(card, columns=columns, show='headings')
for col in columns:
    table.heading(col, text=col)
    table.column(col, anchor='w')

# add vertical scrollbar
vsb = ttk.Scrollbar(card, orient='vertical', command=table.yview)
table.configure(yscrollcommand=vsb.set)
vsb.pack(side=RIGHT, fill='y')

table.pack(fill='both', expand=True, padx=12, pady=12)

# Double-click opens summary popup
table.bind('<Double-1>', lambda e: show_summary(e))

# ----------------------
# Table operations
# ----------------------

def update_table(data_list):
    """Clear the table and insert rows from data_list"""
    # remove old rows
    for r in table.get_children():
        table.delete(r)
    # insert new
    for m in data_list:
        table.insert('', 'end', values=(m.get('name',''), m.get('autor',''), m.get('erscheinungsdatum','')))

# Refresh from backend (all data)
def refresh_table():
    data = fetch_all()
    update_table(data)

# Sorting (toggle ascending/descending)
sort_ascending = True

def sort_by_date():
    global sort_ascending
    data = fetch_all()
    # safe sort: if date is numeric string, convert; otherwise keep as-is
    def key_fn(x):
        try:
            return int(x.get('erscheinungsdatum', '0'))
        except:
            return 0
    data.sort(key=key_fn, reverse=not sort_ascending)
    sort_ascending = not sort_ascending
    update_table(data)

# Search: exact match
def search_book():
    name = search_entry.get().strip()
    if not name:
        refresh_table()
        return
    data = fetch_search(name)
    update_table(data)

# Load category
def load_category():
    cat = category_var.get()
    if cat == 'Alle':
        refresh_table()
    else:
        data = fetch_by_category(cat)
        update_table(data)

# Delete selected row
def delete_selected():
    sel = table.focus()
    if not sel:
        messagebox.showwarning('No selection', 'Please select a book to delete')
        return
    vals = table.item(sel, 'values')
    name = vals[0]
    if messagebox.askyesno('Confirm', f'Delete "{name}"?'):
        ok = api_delete(name)
        if ok:
            refresh_table()
            messagebox.showinfo('Deleted', 'Book deleted')

# ----------------------
# Add Book Window
# ----------------------

def add_book_window():
    # popup window for adding a book
    win = Toplevel(root)
    win.title('Add New Book')
    win.geometry('420x320')
    win.configure(bg=BG)

    # Labels and entries
    Label(win, text='Name', bg=BG, fg=TEXT).pack(anchor='w', padx=16, pady=(12,0))
    name_e = Entry(win, width=48)
    name_e.pack(padx=16, pady=6)

    Label(win, text='Author', bg=BG, fg=TEXT).pack(anchor='w', padx=16, pady=(8,0))
    author_e = Entry(win, width=48)
    author_e.pack(padx=16, pady=6)

    Label(win, text='Date (year)', bg=BG, fg=TEXT).pack(anchor='w', padx=16, pady=(8,0))
    date_e = Entry(win, width=20)
    date_e.pack(padx=16, pady=6)

    Label(win, text='Category', bg=BG, fg=TEXT).pack(anchor='w', padx=16, pady=(8,0))
    cat_var = StringVar()
    cat_combo = ttk.Combobox(win, textvariable=cat_var, state='readonly', values=('Buch','Film','Magazine'))
    cat_combo.current(0)
    cat_combo.pack(padx=16, pady=6)

    # Save button action
    def on_save():
        name = name_e.get().strip()
        author = author_e.get().strip()
        date = date_e.get().strip()
        cat = cat_var.get()
        if not name or not author or not date:
            messagebox.showwarning('Missing', 'Please fill Name, Author and Date')
            return
        item = {"name": name, "kategorie": cat, "autor": author, "erscheinungsdatum": date, "summary": ""}
        ok = api_add(item)
        if ok:
            win.destroy()
            refresh_table()
            messagebox.showinfo('Added', 'Book added successfully')

    Button(win, text='Save', bg=ACCENT, fg='white', relief='flat', command=on_save).pack(pady=12)

# ----------------------
# Summary popup (double-click)
# ----------------------

def show_summary(event):
    sel = table.focus()
    if not sel:
        return
    vals = table.item(sel, 'values')
    name = vals[0]
    # fetch the full item (including summary) from backend
    try:
        resp = requests.get(f"{BASE_URL}/media/item/{name}")
        if resp.status_code != 200:
            messagebox.showerror('Error', 'Could not retrieve item details')
            return
        item = resp.json()
    except Exception as e:
        messagebox.showerror('Error', f'Backend error: {e}')
        return

    # Popup window
    p = Toplevel(root)
    p.title(name)
    p.geometry('640x480')
    p.configure(bg=CARD)

    Label(p, text=name, font=('Inter', 16, 'bold'), bg=CARD, fg=TEXT).pack(pady=(12,6))
    Label(p, text=f"Author: {item.get('autor','')}", bg=CARD, fg=MUTED).pack()
    Label(p, text=f"Date: {item.get('erscheinungsdatum','')}", bg=CARD, fg=MUTED).pack()

    # Text widget for summary (you can write the summary here)
    Label(p, text='Summary (write here):', bg=CARD, fg=TEXT).pack(anchor='w', padx=12, pady=(12,0))
    txt = Text(p, wrap='word', height=18)
    txt.pack(fill='both', expand=True, padx=12, pady=8)

    # prefill existing summary if any
    txt.insert('1.0', item.get('summary',''))

    # Save summary back to JSON
    def save_summary():
        new_s = txt.get('1.0', 'end').strip()
        data = load_media()
        changed = False
        for m in data['medien']:
            if m['name'].lower() == name.lower():
                m['summary'] = new_s
                changed = True
                break
        if changed:
            save_media(data)
            messagebox.showinfo('Saved', 'Summary saved')
        else:
            messagebox.showerror('Error', 'Could not find item to save')

    Button(p, text='Save Summary', bg=ACCENT, fg='white', relief='flat', command=save_summary).pack(pady=8)

# ----------------------
# Final initialization
# ----------------------

# initial load
refresh_table()

# start the Tkinter main loop
root.mainloop()
