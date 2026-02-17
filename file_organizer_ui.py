import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from pathlib import Path

class FileOrganizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("File Organizer")
        self.root.geometry("600x500")
        self.root.configure(bg="#2b2b2b")
        
        self.selected_folder = None
        
        # Title Label
        title = tk.Label(
            root, 
            text="📁 File Organizer", 
            font=("Arial", 24, "bold"),
            bg="#2b2b2b",
            fg="#ffffff"
        )
        title.pack(pady=20)
        
        # Folder selection frame
        folder_frame = tk.Frame(root, bg="#2b2b2b")
        folder_frame.pack(pady=10, padx=20, fill="x")
        
        self.folder_label = tk.Label(
            folder_frame,
            text="No folder selected",
            font=("Arial", 10),
            bg="#3c3c3c",
            fg="#ffffff",
            relief="sunken",
            anchor="w",
            padx=10,
            pady=5
        )
        self.folder_label.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        select_btn = tk.Button(
            folder_frame,
            text="Browse",
            command=self.select_folder,
            font=("Arial", 10),
            bg="#007acc",
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=5
        )
        select_btn.pack(side="right")
        
        # Organize button
        organize_btn = tk.Button(
            root,
            text="🗂️ Organize Files",
            command=self.organize_files,
            font=("Arial", 14, "bold"),
            bg="#28a745",
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=30,
            pady=15
        )
        organize_btn.pack(pady=20)
        
        # Log area
        log_label = tk.Label(
            root,
            text="Activity Log:",
            font=("Arial", 11, "bold"),
            bg="#2b2b2b",
            fg="#ffffff",
            anchor="w"
        )
        log_label.pack(padx=20, anchor="w")
        
        self.log_text = scrolledtext.ScrolledText(
            root,
            height=15,
            font=("Consolas", 9),
            bg="#1e1e1e",
            fg="#00ff00",
            relief="sunken",
            wrap="word"
        )
        self.log_text.pack(pady=5, padx=20, fill="both", expand=True)
        
        # Initial log message
        self.log("Welcome! Select a folder to organize files by extension.")
        
    def select_folder(self):
        folder = filedialog.askdirectory(title="Select Folder to Organize")
        if folder:
            self.selected_folder = folder
            self.folder_label.config(text=folder)
            self.log(f"Selected folder: {folder}")
        
    def log(self, message):
        self.log_text.insert("end", f"➤ {message}\n")
        self.log_text.see("end")
        self.root.update()
        
    def organize_files(self):
        if not self.selected_folder:
            messagebox.showwarning("No Folder", "Please select a folder first!")
            return
        
        try:
            self.log("\n" + "="*50)
            self.log("Starting file organization...")
            
            files_organized = 0
            folders_created = []
            
            # Get all files in the selected folder
            for file in os.listdir(self.selected_folder):
                file_path = os.path.join(self.selected_folder, file)
                
                # Skip if it's a directory
                if os.path.isdir(file_path):
                    continue
                
                # Get file extension
                if "." not in file:
                    self.log(f"⊗ Skipped (no extension): {file}")
                    continue
                
                ext = file.split(".")[-1].lower()
                
                # Create extension folder if it doesn't exist
                ext_folder = os.path.join(self.selected_folder, ext)
                if not os.path.exists(ext_folder):
                    os.makedirs(ext_folder)
                    folders_created.append(ext)
                    self.log(f"✓ Created folder: {ext}/")
                
                # Move file to extension folder
                try:
                    destination = os.path.join(ext_folder, file)
                    # Check if file already exists at destination
                    if os.path.exists(destination):
                        self.log(f"⊗ Already exists: {file}")
                    else:
                        shutil.move(file_path, destination)
                        files_organized += 1
                        self.log(f"✓ Moved: {file} → {ext}/")
                except Exception as e:
                    self.log(f"✗ Error moving {file}: {str(e)}")
            
            self.log("="*50)
            self.log(f"✓ Organization complete!")
            self.log(f"  • Files organized: {files_organized}")
            self.log(f"  • Folders created: {len(folders_created)}")
            
            messagebox.showinfo(
                "Success!", 
                f"Files organized successfully!\n\n"
                f"Files moved: {files_organized}\n"
                f"Folders created: {len(folders_created)}"
            )
            
        except Exception as e:
            self.log(f"✗ Error: {str(e)}")
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = FileOrganizerApp(root)
    root.mainloop()
