# 📚 Online Library Platform — by Sabina

A simple online library system built in one Python file that includes:

- Flask backend (REST API)
- Tkinter frontend (GUI application)
- Persistent JSON storage (media.json)
- Features: list, search, filter, sort, add, delete, and edit summaries
- Minimalistic modern UI design

This project is created for learning and university submission.

---

## 🚀 Features

### Backend (Flask API)

Runs automatically in a background thread.

Endpoints provided:

- GET /media — list all media  
- GET /media/category/<cat> — filter by category  
- GET /media/search/<name> — exact-name search  
- GET /media/item/<name> — fetch a single item including full summary  
- POST /media/add — add a new media item  
- DELETE /media/delete/<name> — delete by name  

All data is stored in **media.json**, which persists across runs.

---

## 🎨 Frontend (Tkinter GUI)

The graphical interface allows:

- Listing all books
- Searching by exact name
- Filtering by category (Buch, Film, Magazine)
- Sorting by year of appearance (ascending or descending)
- Adding new books/media
- Deleting selected entries
- Double-clicking an entry to open a summary editor window



