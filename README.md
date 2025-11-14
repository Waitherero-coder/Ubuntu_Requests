# Ubuntu Image Fetcher

A Python tool designed to mindfully fetch images from the web while upholding the Ubuntu philosophy of **community**, **respect**, **sharing**, and **practicality**.

This program allows users to download one or multiple images using their URLs, safely store them in an organized folder, and handle potential network and file errors gracefully.  
The extended version includes **duplicate detection**, **content-type verification**, and **unsafe URL protection**.

---

## ✨ Features

### ✔ Fetch Single or Multiple Images  
Enter one or more URLs (separated by spaces) and the program will download each image.

### ✔ Directory Creation  
Automatically creates a `Fetched_Images/` folder for storing downloaded files using:
```python
os.makedirs("Fetched_Images", exist_ok=True)
```
