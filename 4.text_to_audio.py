from gtts import gTTS

def text_file_to_audio(input_file, output_file):
    # Open and read the content from the text file
    try:
        with open(input_file, 'r', encoding='utf-8') as file:
            text = file.read()
    except FileNotFoundError:
        print(f"File {input_file} not found.")
        return

    # Convert the text to speech using gTTS
    tts = gTTS(text=text, lang='hi', slow=False)  # slow=False for normal speed

    # Save the speech to an audio file
    tts.save(output_file)
    print(f"Audio saved to {output_file}")

# Specify the input text file and output audio file
input_file = 'translated.txt'  # Replace with the path to your text file
output_file = 'output.mp3'  # Output audio file (it will be saved as .mp3)

# Call the function to convert the text file to audio
text_file_to_audio(input_file, output_file)
