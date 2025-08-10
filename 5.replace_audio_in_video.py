from moviepy.editor import VideoFileClip, AudioFileClip

# Path to your video and new audio file
video_file = "sample.mp4"  # Your video file
audio_file = "output.mp3"    # Your new audio file

# Load the video and the new audio file
video_clip = VideoFileClip(video_file)
audio_clip = AudioFileClip(audio_file)

# Set the audio of the video to the new audio file
video_with_new_audio = video_clip.set_audio(audio_clip)

# Save the new video with the replaced audio
output_video = "output_video.mp4"
video_with_new_audio.write_videofile(output_video, codec='libx264', audio_codec='aac')

print(f"Video with new audio saved as {output_video}")
