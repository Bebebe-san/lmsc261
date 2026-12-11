import customtkinter as ctk

import cv2




ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.title("Film Scoring Calculator")
app.geometry("600x500")

title = ctk.CTkLabel(
    app,
    text="Film Scoring Calculator",
    font=("Arial", 24)
)

title.pack(pady=30)


# Start Timecode
start_label = ctk.CTkLabel(app, text="Start Timecode")
start_label.pack()

start_entry = ctk.CTkEntry(app, width=250)
start_entry.insert(0, "01:00:00:00")
start_entry.pack(pady=5)

# End Timecode
end_label = ctk.CTkLabel(app, text="End Timecode")
end_label.pack()

end_entry = ctk.CTkEntry(app, width=250)
end_entry.insert(0, "01:01:30:00")
end_entry.pack(pady=5)

# Frame Rate
fps_label = ctk.CTkLabel(app, text="Frame Rate (FPS)")
fps_label.pack()

fps_menu = ctk.CTkOptionMenu(
    app,
    values=["23.976", "24", "25", "29.97", "30"],
    width=250
)
fps_menu.set("23.976")
fps_menu.pack(pady=5)

# Tempo
bpm_label = ctk.CTkLabel(app, text="Tempo (BPM)")
bpm_label.pack()

bpm_entry = ctk.CTkEntry(app, width=250)
bpm_entry.insert(0, "80")
bpm_entry.pack(pady=5)

# Time Signature
meter_label = ctk.CTkLabel(app, text="Time Signature")
meter_label.pack()

meter_menu = ctk.CTkOptionMenu(
    app,
    values=["2/4", "3/4", "4/4", "5/4",
            "6/8", "7/8", "9/8", "12/8"],
    width=250
)
meter_menu.set("4/4")
meter_menu.pack(pady=5)

def calculate():
    print("Calculating...")

submit_button = ctk.CTkButton(app, text="Calculate", width=250, command=calculate)
submit_button.pack(pady=20)

# Import Video Button
video_button = ctk.CTkButton(
    app,
    text="Import Video",
    width=250,
    command=import_video
)
video_button.pack(pady=10)


# Video Information
video_info = ctk.CTkLabel(
    app,
    text="No video selected",
    font=("Arial", 14),
    justify="left"
)
video_info.pack(pady=10)

app.mainloop()
