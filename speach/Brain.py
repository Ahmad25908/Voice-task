import speech_recognition as sr  # type: ignore
import pyttsx3  # type: ignore

# Function to convert text to speech
def speak_text(text):
    engine = pyttsx3.init()  
    engine.say(text)  
    engine.runAndWait() 


recognizer = sr.Recognizer()

print("Speak something! (Say 'exit' to stop)")

while True:
    try:
       
        with sr.Microphone() as source:
       
            recognizer.adjust_for_ambient_noise(source, duration=0.2)
            
            
            audio = recognizer.listen(source)
            
            
            text = recognizer.recognize_google(audio).lower()
            
            print(f"You said: {text}")
            
            
            speak_text(text)
            
            
            if 'exit' in text:
                speak_text("Goodbye!")
                break
    
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
    except sr.UnknownValueError:
        print("Sorry, I didn't understand that.")
    except Exception as e:
        print(f"An error occurred: {e}")