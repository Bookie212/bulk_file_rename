# 🗂️ Bulk File Renamer

A simple yet powerful **Python automation script** that automatically renames and organizes files based on their type.  
Perfect for keeping folders neat and consistent — ideal for **IT Support**, **Automation**, or **DevOps practice**.

---

## ✨ Features

✅ Automatically renames files based on their extensions  
✅ Skips already-renamed files  
✅ Works on **Windows**, **macOS**, and **Linux**  
✅ Prevents duplicate naming conflicts  
✅ Handles uppercase/lowercase file extensions  
✅ Lightweight — no external dependencies needed  

---

## 🧠 Example

### 📂 Before
photo.jpg
report.DOCX
song.MP3
data.PDF
notes.txt

### ✅ After
pics_1.jpg
text_1.docx
music_1.mp3
pdf_1.pdf
text_2.txt

---

## ⚙️ How It Works

1. Loops through every file in a chosen directory  
2. Detects the file type using its extension  
3. Assigns a name prefix:
   - 🖼️ `pics_` for `.jpg`, `.jpeg`, `.png`
   - 📄 `text_` for `.docx`, `.txt`
   - 🎵 `music_` for `.mp3`
   - 📕 `pdf_` for `.pdf`
   - 📁 `file_` for all others  
4. Renames files incrementally (`pics_1.jpg`, `pics_2.jpg`, etc.)
5. Skips folders and files that are already renamed

---

🧰 Requirements

Python 3.6+
No third-party libraries needed (uses os only)

🪄 How to Run

Clone or download this repository
Edit the folder path inside the script:
folder = r"C:\Users\user\Desktop\sample folder"
Run it:
python rename_files.py

✅ That’s it! Your files will be renamed automatically.

🌱 What I Learned

1. File handling with the os module
2. Using os.path.splitext() and os.path.join() safely
3. Automating repetitive system tasks with Python
4. Writing reusable functions with error handling

🚀 Future Improvements

1. Add CLI arguments (e.g., python rename.py "C:\Path")
2. Move files into categorized folders automatically
3. Add a progress bar or log file
4. Turn into a GUI tool for non-technical users

👩🏽‍💻 Author

Bukola Hambolu
📧 hambolubukola650@gmail.com
🔗 [LinkedIn](https://www.linkedin.com/in/bukola-hambolu-71a581209/)

💼 Aspiring DevOps Engineer | IT Support & Cloud Enthusiast

⭐️ If you found this project helpful, consider starring the repo!