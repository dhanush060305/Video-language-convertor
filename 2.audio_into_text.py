import speech_recognition as sr

# Initialize recognizer
recognizer = sr.Recognizer()

# Load your audio file
audio_file = "output_audio.wav"  # You can also use MP3, but you'll need to convert it to WAV first

# Open the audio file and recognize speech
with sr.AudioFile(audio_file) as source:
    audio_data = recognizer.record(source)  # Read the entire audio file

    try:
        # Recognize the speech in the audio file using Google Web Speech API
        text = recognizer.recognize_google(audio_data)
        print(text)
        
        # Save the text to a text file
        with open("output_text.txt", "w") as text_file:
            text_file.write(text)

    except sr.UnknownValueError:
        print("Sorry, the speech was unintelligible.")
    except sr.RequestError:
        print("Could not request results from Google Web Speech API.")
