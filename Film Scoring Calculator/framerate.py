from pymediainfo import MediaInfo

media_info = MediaInfo.parse("Abe_Naoki_CC_DUB.mp4")

video = media_info.video_tracks[0]

fps = float(video.frame_rate)
duration = float(video.duration) / 1000
total_frames = video.frame_count

print(f"Frame Rate: {fps} fps")
print(f"Video Duration: {duration:.2f} seconds")
print(f"Total Frames: {total_frames}")
