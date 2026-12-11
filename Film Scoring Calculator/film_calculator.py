import customtkinter as ctk
from pymediainfo import MediaInfo
from tkinter import filedialog
import os
import math


# Appearance Settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
# Main Window
app = ctk.CTk()
app.title("Film Scoring Calculator")
app.geometry("600x750")
# Import Video Function
def import_video():
    file_path = filedialog.askopenfilename(
        filetypes=[("Video Files", "*.mp4 *.mov")]
    )
    if file_path:
        media_info = MediaInfo.parse(file_path)
        video = media_info.video_tracks[0]

        fps = float(video.frame_rate) 
        duration = float(video.duration) / 1000 # ミリ秒を秒に変換
        total_frames = video.frame_count # 総フレーム数を取得
        fps_entry.delete(0, "end")
        fps_entry.insert(0, fps)
        video_info.configure(               # configure：ウィジェットの設定を変更
            text=f"Frame Rate: {fps} fps\n" # \n：改行
                 f"Video Duration: {duration:.2f} seconds\n" # .2f：小数点以下2桁で表示
                 f"Total Frames: {total_frames}" # f：文字列の中に変数の値を入れる
        )        
# Timecode to Seconds
def timecode_to_seconds(timecode, fps):
    hours, minutes, seconds, frames = map(int, timecode.split(":"))
    nominal_fps = round(fps)
    total_frames = (
        (hours * 3600 + minutes * 60 + seconds)
        * nominal_fps + frames
    )
    total_seconds = total_frames / fps  # 総フレーム数を実際の秒数に変換
    return total_seconds
# Calculate
def calculate():
    start_tc = start_entry.get()
    end_tc = end_entry.get()
    fps = float(fps_entry.get())
    start = timecode_to_seconds(start_tc, fps) # Timecodeを秒数に変換する
    end = timecode_to_seconds(end_tc, fps)
    difference = end - start
    tempo = float(bpm_entry.get())
    meter = meter_menu.get()
    numerator, denominator = map(int, meter.split("/")) # 拍子を分子と分母に分ける
    secondsPerBeat = 60 / tempo # 4分音符1拍あたりの秒数
    beatsPerMeasure = numerator * 4 / denominator # 1小節に含まれる4分音符の数
    secondsPerMeasure = secondsPerBeat * beatsPerMeasure # 1小節あたりの秒数
    measuresNeeded = difference / secondsPerMeasure # 必要な小節数
    endMeasure = int(measuresNeeded) + 1 # 終了地点の小節番号
    endBeat = (measuresNeeded % 1) * numerator + 1 # 終了地点の拍番号
    result_label.configure(
    text=f"Duration: {difference:.2f} seconds\n"
         f"Seconds per Measure: {secondsPerMeasure:.2f}\n"
         f"Measures Needed: {measuresNeeded:.2f}\n"
         f"End Measure: {endMeasure}\n"
         f"End Beat: {endBeat:.2f}"
)
# Title
title = ctk.CTkLabel(
    app,
    text="Film Scoring Calculator",
    font=("Arial", 28, "bold")
)
title.pack(pady=25)
# Import Video Button
video_button = ctk.CTkButton(
    app,
    text="Import Video",
    width=250,
    height=40,
    command=import_video
)
video_button.pack(pady=15)
# Video Information Label
video_info = ctk.CTkLabel(
    app,
    text="No video imported.",
)
video_info.pack(pady=15)
# Start Timecode
ctk.CTkLabel(app, text="Start Timecode").pack()
start_entry = ctk.CTkEntry(app, width=250)
start_entry.pack()
start_entry.insert(0, "00:00:00:00")
# End Timecode
ctk.CTkLabel(app, text="End Timecode").pack()
end_entry = ctk.CTkEntry(app, width=250)
end_entry.pack()
end_entry.insert(0, "00:00:00:00")
# Frame Rate
ctk.CTkLabel(app, text="Frame Rate").pack()
fps_entry = ctk.CTkEntry(app, width=250)
fps_entry.pack()
# Tempo
ctk.CTkLabel(app, text="Tempo (BPM)").pack()
bpm_entry = ctk.CTkEntry(app, width=250)
bpm_entry.pack()
# Time Signature
ctk.CTkLabel(app, text="Time Signature").pack()
meter_menu = ctk.CTkOptionMenu(
    app,
    values=["2/4", "3/4", "4/4", "5/4", "6/8", "7/8", "9/8", "12/8"],
    width=250
)
meter_menu.pack()
meter_menu.set("4/4")
# Calculate Button
calculate_button = ctk.CTkButton(
    app,
    text="Calculate",
    width=250,
    height=40,
    command=calculate
)
calculate_button.pack(pady=20)
# Result
result_label = ctk.CTkLabel(
    app,
    text="I'm here."
)
result_label.pack(pady=10)


app.mainloop()
