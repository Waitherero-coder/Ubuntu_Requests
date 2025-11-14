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
### ✔ Robust Error Handling

* Network timeouts

* Invalid URLs

* 404/500 HTTP errors

* Non-image content

* Unknown failures

* No crashes — all errors handled respectfully.

### ✔ Image Validation

* The program checks:

* Whether the response is actually an image

* Important headers such as Content-Type

* Ensures safety when downloading from unknown sources

### ✔ Duplicate Detection

Uses an MD5 hash to prevent saving the same image more than once.

### ✔ Smart Filename Extraction

* Extracts filename from URL

* If missing, generates a unique fallback name
(e.g. image_4f6a8b9c.jpg)

## 🌍 Ubuntu Principles in Action
#### Community

Accepts multiple URLs, enabling interaction with diverse sources across the web.

#### Respect

Handles errors gently without crashing.
Informs the user clearly about network or URL-related issues.



#### Sharing

All images are stored in a neatly organized directory for future use and redistribution.

#### Practicality

Solves a real-world problem: fetching and storing online images safely.

## 🚀 How to Run
#### 1. Clone the repository
```bash 
git clone https://github.com/<your-username>/Ubuntu_Requests.git
```
#### 2. Navigate into the project directory
```bash
cd Ubuntu_Requests
```
#### 3. Install dependencies
```bash
pip install requests
```
#### 4. Run the script
```bash
python image_fetcher.py
```
## 🧪 Example Usage
```bash
Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Enter one or more image URLs (separate with spaces):
https://example.com/photo.jpg https://example.com/wallpaper.png

Fetching: https://example.com/photo.jpg
Successfully fetched!!: photo.jpg
✓Image saved at Fetched_Images/photo.jpg

Fetching: https://example.com/wallpaper.png
Successfully fetched!!: wallpaper.png
✓ Image saved at Fetched_Images/wallpaper.png

Connection strengthened. Community enriched.
Sharing preserved. Safety respected.
```
## 🛡 Precautions When Downloading Files

This tool incorporates safety measures such as:

* Validating that the content is an image

* Avoiding unsafe (non-http/https) URLs

* Rejecting unknown content types

* Avoiding duplicates

* Graceful network failure handling

## 📂 Project Structure
```bash
Ubuntu_Requests/
│
├── requestz.py      # Main program
├── README.md             # Project documentation
└── Fetched_Images/       # Automatically created image storage folder
```
## 🤝 Contribution

This project embodies the Ubuntu spirit — “I am because we are.”
Feel free to fork, improve, and share.

## 🧡 Acknowledgements

Inspired by Ubuntu philosophy and built to promote mindful, community-centered computing.
