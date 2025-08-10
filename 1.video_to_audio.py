from moviepy.editor import VideoFileClip

# Load the video file (replace with your video file path)
video = VideoFileClip("sample.mp4")  # Change 'your_video.mp4' to your video file path

# Extract the audio from the video
audio = video.audio

# Save the audio as an .mp3 file (you can change to .wav, .ogg, etc.)
audio.write_audiofile("output_audio.wav")  # Change the file name and format if needed

