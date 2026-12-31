import os

import speech_recognition as sr
from pydub import AudioSegment


def batch_convert_m4a_to_wav(input_folder, output_folder):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for file in os.listdir(input_folder):
        if file.endswith(".m4a"):
            input_path = os.path.join(input_folder, file)
            output_path = os.path.join(output_folder, file.replace(".m4a", ".wav"))
            audio = AudioSegment.from_file(input_path, format="m4a")
            audio.export(output_path, format="wav")
            print(f"Converted: {file} -> {output_path}")


# batch_convert_m4a_to_wav(
#     "/Users/kyungpyokim/Downloads/dsdigitalknoxmeeting",
#     "/Users/kyungpyokim/Downloads/dsdigitalknoxmeeting",
# )


wav_path = "/Users/kyungpyokim/Downloads/dsdigitalknoxmeeting/Voice 001 (1).wav"
# Initialize recognizer
recognizer = sr.Recognizer()

# Convert audio to text
with sr.AudioFile(wav_path) as source:
    audio_data = recognizer.record(source)
    try:
        text_transcription = recognizer.recognize_google(audio_data)
    except sr.UnknownValueError:
        text_transcription = "Could not understand the audio."
    except sr.RequestError:
        text_transcription = "Error with the speech recognition service."

# Display transcription
print(text_transcription)
