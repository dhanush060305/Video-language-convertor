from deep_translator import GoogleTranslator

# Function to translate text from a file
def translate_file(input_file, output_file, src_language='en', target_language='hi'):
    try:
        # Open the input file and read its content
        with open(input_file, 'r', encoding='utf-8') as file:
            text = file.read()

        # Translate the text
        translated_text = GoogleTranslator(source=src_language, target=target_language).translate(text)

        # Write the translated text to the output file
        with open(output_file, 'w', encoding='utf-8') as file:
            file.write(translated_text)

        print(f"Translation successful! Translated text is saved in {output_file}")

    except Exception as e:
        print(f"An error occurred: {e}")

# Specify the input and output file paths, and the source and target languages
input_file = 'output_text.txt'  # Input text file
output_file = 'translated.txt'  # Output file where translated text will be saved
src_language = 'en'  # Source language (English)
target_language = 'hi'  # Target language (Spanish)

# Call the translation function
translate_file(input_file, output_file, src_language, target_language)
