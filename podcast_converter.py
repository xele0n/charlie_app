#!/usr/bin/env python3
"""
Podcast Audio to Video Converter
Converts audio files to video files with a background image for easy uploading.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import threading
from pathlib import Path
import sys

# Check if moviepy is available
try:
    from moviepy.editor import AudioFileClip, ImageClip, CompositeVideoClip, ColorClip
    from PIL import Image, ImageDraw, ImageFont
    MOVIEPY_AVAILABLE = True
except ImportError:
    MOVIEPY_AVAILABLE = False

class PodcastConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Podcast Audio to Video Converter")
        self.root.geometry("600x500")
        self.root.configure(bg="#2b2b2b")
        
        # Variables
        self.audio_files = []
        self.output_directory = tk.StringVar()
        self.background_image = tk.StringVar()
        self.progress_var = tk.DoubleVar()
        self.status_text = tk.StringVar(value="Ready to convert audio files")
        
        # Set default output directory
        self.output_directory.set(str(Path.home() / "Desktop" / "Converted_Videos"))
        
        self.setup_ui()
        
        # Check dependencies
        if not MOVIEPY_AVAILABLE:
            messagebox.showerror("Missing Dependencies", 
                               "Required packages not found. Please install moviepy and Pillow:\n\n"
                               "pip install moviepy pillow")
            sys.exit(1)
    
    def setup_ui(self):
        # Main title
        title_label = tk.Label(self.root, text="🎙️ Podcast Audio to Video Converter", 
                              font=("Arial", 16, "bold"), 
                              fg="#ffffff", bg="#2b2b2b")
        title_label.pack(pady=20)
        
        # Audio files section
        audio_frame = tk.Frame(self.root, bg="#2b2b2b")
        audio_frame.pack(fill="x", padx=20, pady=10)
        
        tk.Label(audio_frame, text="Select Audio Files:", 
                font=("Arial", 12, "bold"), fg="#ffffff", bg="#2b2b2b").pack(anchor="w")
        
        audio_button_frame = tk.Frame(audio_frame, bg="#2b2b2b")
        audio_button_frame.pack(fill="x", pady=5)
        
        self.select_audio_btn = tk.Button(audio_button_frame, text="Choose Audio Files", 
                                         command=self.select_audio_files,
                                         bg="#4CAF50", fg="white", font=("Arial", 10, "bold"),
                                         relief="flat", padx=20, pady=5)
        self.select_audio_btn.pack(side="left")
        
        self.audio_count_label = tk.Label(audio_button_frame, text="No files selected", 
                                         fg="#cccccc", bg="#2b2b2b")
        self.audio_count_label.pack(side="left", padx=(10, 0))
        
        # Background image section
        bg_frame = tk.Frame(self.root, bg="#2b2b2b")
        bg_frame.pack(fill="x", padx=20, pady=10)
        
        tk.Label(bg_frame, text="Background Image (optional):", 
                font=("Arial", 12, "bold"), fg="#ffffff", bg="#2b2b2b").pack(anchor="w")
        
        bg_button_frame = tk.Frame(bg_frame, bg="#2b2b2b")
        bg_button_frame.pack(fill="x", pady=5)
        
        self.select_bg_btn = tk.Button(bg_button_frame, text="Choose Background Image", 
                                      command=self.select_background_image,
                                      bg="#2196F3", fg="white", font=("Arial", 10, "bold"),
                                      relief="flat", padx=20, pady=5)
        self.select_bg_btn.pack(side="left")
        
        self.create_bg_btn = tk.Button(bg_button_frame, text="Create Default Background", 
                                      command=self.create_default_background,
                                      bg="#FF9800", fg="white", font=("Arial", 10, "bold"),
                                      relief="flat", padx=20, pady=5)
        self.create_bg_btn.pack(side="left", padx=(10, 0))
        
        self.bg_status_label = tk.Label(bg_frame, text="Will use default solid color background", 
                                       fg="#cccccc", bg="#2b2b2b")
        self.bg_status_label.pack(anchor="w", pady=2)
        
        # Output directory section
        output_frame = tk.Frame(self.root, bg="#2b2b2b")
        output_frame.pack(fill="x", padx=20, pady=10)
        
        tk.Label(output_frame, text="Output Directory:", 
                font=("Arial", 12, "bold"), fg="#ffffff", bg="#2b2b2b").pack(anchor="w")
        
        output_button_frame = tk.Frame(output_frame, bg="#2b2b2b")
        output_button_frame.pack(fill="x", pady=5)
        
        self.select_output_btn = tk.Button(output_button_frame, text="Choose Output Folder", 
                                          command=self.select_output_directory,
                                          bg="#9C27B0", fg="white", font=("Arial", 10, "bold"),
                                          relief="flat", padx=20, pady=5)
        self.select_output_btn.pack(side="left")
        
        self.output_label = tk.Label(output_frame, textvariable=self.output_directory, 
                                    fg="#cccccc", bg="#2b2b2b", wraplength=500)
        self.output_label.pack(anchor="w", pady=2)
        
        # Convert button
        self.convert_btn = tk.Button(self.root, text="🎬 Convert to Video", 
                                    command=self.start_conversion,
                                    bg="#E91E63", fg="white", font=("Arial", 14, "bold"),
                                    relief="flat", padx=30, pady=10)
        self.convert_btn.pack(pady=20)
        
        # Progress section
        progress_frame = tk.Frame(self.root, bg="#2b2b2b")
        progress_frame.pack(fill="x", padx=20, pady=10)
        
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                           maximum=100, length=400)
        self.progress_bar.pack(fill="x")
        
        self.status_label = tk.Label(progress_frame, textvariable=self.status_text, 
                                    fg="#ffffff", bg="#2b2b2b")
        self.status_label.pack(pady=5)
    
    def select_audio_files(self):
        filetypes = [
            ('Audio Files', '*.mp3 *.wav *.m4a *.aac *.flac *.ogg'),
            ('All Files', '*.*')
        ]
        
        files = filedialog.askopenfilenames(
            title="Select Audio Files",
            filetypes=filetypes
        )
        
        if files:
            self.audio_files = list(files)
            count = len(self.audio_files)
            self.audio_count_label.config(text=f"{count} file{'s' if count != 1 else ''} selected")
    
    def select_background_image(self):
        filetypes = [
            ('Image Files', '*.png *.jpg *.jpeg *.bmp *.gif'),
            ('All Files', '*.*')
        ]
        
        file = filedialog.askopenfilename(
            title="Select Background Image",
            filetypes=filetypes
        )
        
        if file:
            self.background_image.set(file)
            self.bg_status_label.config(text=f"Using: {Path(file).name}")
    
    def create_default_background(self):
        """Create a default podcast-style background image"""
        try:
            # Create output directory if it doesn't exist
            os.makedirs(self.output_directory.get(), exist_ok=True)
            bg_path = Path(self.output_directory.get()) / "podcast_background.png"
            
            # Create a 1920x1080 background
            img = Image.new('RGB', (1920, 1080), color='#1a1a2e')
            draw = ImageDraw.Draw(img)
            
            # Add gradient effect
            for i in range(1080):
                color_val = int(26 + (i / 1080) * 30)  # Gradient from #1a1a2e to darker
                color = (color_val, color_val, min(color_val + 20, 255))
                draw.line([(0, i), (1920, i)], fill=color)
            
            # Add podcast text
            try:
                # Try to use a system font
                font_large = ImageFont.truetype("arial.ttf", 120)
                font_small = ImageFont.truetype("arial.ttf", 60)
            except:
                # Fallback to default font
                font_large = ImageFont.load_default()
                font_small = ImageFont.load_default()
            
            # Add main text
            text1 = "🎙️ PODCAST"
            text2 = "AUDIO CONTENT"
            
            # Get text sizes and center them
            bbox1 = draw.textbbox((0, 0), text1, font=font_large)
            bbox2 = draw.textbbox((0, 0), text2, font=font_small)
            
            x1 = (1920 - (bbox1[2] - bbox1[0])) // 2
            y1 = (1080 - (bbox1[3] - bbox1[1])) // 2 - 50
            
            x2 = (1920 - (bbox2[2] - bbox2[0])) // 2
            y2 = y1 + 150
            
            # Draw text with shadow effect
            draw.text((x1 + 3, y1 + 3), text1, fill='#000000', font=font_large)
            draw.text((x1, y1), text1, fill='#ffffff', font=font_large)
            
            draw.text((x2 + 2, y2 + 2), text2, fill='#000000', font=font_small)
            draw.text((x2, y2), text2, fill='#cccccc', font=font_small)
            
            img.save(bg_path)
            self.background_image.set(str(bg_path))
            self.bg_status_label.config(text=f"Created: {bg_path.name}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create background image: {str(e)}")
    
    def select_output_directory(self):
        directory = filedialog.askdirectory(title="Select Output Directory")
        if directory:
            self.output_directory.set(directory)
    
    def start_conversion(self):
        if not self.audio_files:
            messagebox.showwarning("No Files", "Please select audio files to convert.")
            return
        
        # Disable convert button during conversion
        self.convert_btn.config(state="disabled")
        self.progress_var.set(0)
        self.status_text.set("Starting conversion...")
        
        # Run conversion in separate thread to avoid blocking UI
        thread = threading.Thread(target=self.convert_files)
        thread.daemon = True
        thread.start()
    
    def convert_files(self):
        try:
            # Create output directory
            output_dir = Path(self.output_directory.get())
            output_dir.mkdir(parents=True, exist_ok=True)
            
            total_files = len(self.audio_files)
            
            for i, audio_file in enumerate(self.audio_files):
                self.status_text.set(f"Converting {Path(audio_file).name}...")
                
                try:
                    # Load audio file
                    audio = AudioFileClip(audio_file)
                    
                    # Create video
                    if self.background_image.get() and Path(self.background_image.get()).exists():
                        # Use selected background image
                        video = ImageClip(self.background_image.get()).set_duration(audio.duration)
                    else:
                        # Use solid color background
                        video = ColorClip(size=(1920, 1080), color=(26, 26, 46)).set_duration(audio.duration)
                    
                    # Combine video and audio
                    final_video = video.set_audio(audio)
                    
                    # Generate output filename
                    input_name = Path(audio_file).stem
                    output_file = output_dir / f"{input_name}_video.mp4"
                    
                    # Write video file
                    final_video.write_videofile(
                        str(output_file),
                        fps=24,
                        codec='libx264',
                        audio_codec='aac',
                        verbose=False,
                        logger=None
                    )
                    
                    # Clean up
                    audio.close()
                    video.close()
                    final_video.close()
                    
                except Exception as e:
                    messagebox.showerror("Conversion Error", 
                                       f"Failed to convert {Path(audio_file).name}:\n{str(e)}")
                
                # Update progress
                progress = ((i + 1) / total_files) * 100
                self.progress_var.set(progress)
            
            self.status_text.set(f"Conversion complete! {total_files} files converted.")
            messagebox.showinfo("Success", 
                              f"Successfully converted {total_files} audio file(s) to video!\n\n"
                              f"Output directory: {output_dir}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Conversion failed: {str(e)}")
        finally:
            # Re-enable convert button
            self.convert_btn.config(state="normal")
            if self.progress_var.get() < 100:
                self.progress_var.set(0)
                self.status_text.set("Ready to convert audio files")

def main():
    root = tk.Tk()
    app = PodcastConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main()
