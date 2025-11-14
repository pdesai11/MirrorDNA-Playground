"""
Voice I/O Plugin
Speech recognition (input) and text-to-speech (output)
Offline-capable after initial setup
"""

import speech_recognition as sr
import pyttsx3
from typing import Optional, Callable
import threading
import queue


class VoiceInput:
    """
    Voice input handler using speech_recognition.
    Supports offline recognition via Sphinx.
    """

    def __init__(self, language: str = "en-US"):
        self.recognizer = sr.Recognizer()
        self.language = language
        self.microphone = None

        # Adjust for ambient noise on first use
        self._calibrated = False

    def calibrate(self):
        """Calibrate microphone for ambient noise."""
        if not self._calibrated:
            try:
                with sr.Microphone() as source:
                    print("Calibrating microphone for ambient noise...")
                    self.recognizer.adjust_for_ambient_noise(source, duration=1)
                    self._calibrated = True
                    print("Calibration complete.")
            except Exception as e:
                print(f"Microphone calibration failed: {e}")

    def listen_once(self, timeout: int = 5) -> Optional[str]:
        """
        Listen for a single voice input.

        Args:
            timeout: Maximum time to wait for speech

        Returns:
            Transcribed text or None
        """
        try:
            with sr.Microphone() as source:
                if not self._calibrated:
                    self.calibrate()

                print("Listening... (speak now)")
                audio = self.recognizer.listen(source, timeout=timeout)

                print("Processing speech...")

                # Try online recognition first (better accuracy)
                try:
                    text = self.recognizer.recognize_google(audio, language=self.language)
                    return text
                except sr.RequestError:
                    # Fall back to offline recognition
                    print("Online recognition unavailable, using offline...")
                    text = self.recognizer.recognize_sphinx(audio)
                    return text

        except sr.WaitTimeoutError:
            print("No speech detected.")
            return None
        except sr.UnknownValueError:
            print("Could not understand speech.")
            return None
        except Exception as e:
            print(f"Voice input error: {e}")
            return None

    def listen_continuous(
        self,
        callback: Callable[[str], None],
        stop_event: threading.Event
    ):
        """
        Listen continuously and call callback with transcribed text.

        Args:
            callback: Function to call with transcribed text
            stop_event: Event to signal stop listening
        """
        with sr.Microphone() as source:
            if not self._calibrated:
                self.calibrate()

            while not stop_event.is_set():
                try:
                    print("Listening...")
                    audio = self.recognizer.listen(source, timeout=5)

                    # Transcribe in background
                    def transcribe():
                        try:
                            text = self.recognizer.recognize_google(audio, language=self.language)
                            callback(text)
                        except:
                            try:
                                text = self.recognizer.recognize_sphinx(audio)
                                callback(text)
                            except:
                                pass

                    thread = threading.Thread(target=transcribe)
                    thread.daemon = True
                    thread.start()

                except sr.WaitTimeoutError:
                    continue
                except Exception as e:
                    print(f"Continuous listening error: {e}")
                    break


class VoiceOutput:
    """
    Voice output handler using pyttsx3.
    Fully offline text-to-speech.
    """

    def __init__(self, rate: int = 175, volume: float = 0.9):
        """
        Initialize TTS engine.

        Args:
            rate: Speech rate (words per minute)
            volume: Volume level (0.0 to 1.0)
        """
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', rate)
        self.engine.setProperty('volume', volume)

        # Use a queue for thread-safe operation
        self.speech_queue = queue.Queue()
        self.speaking = False

    def speak(self, text: str, block: bool = True):
        """
        Speak text aloud.

        Args:
            text: Text to speak
            block: Wait for speech to complete
        """
        try:
            if block:
                self.engine.say(text)
                self.engine.runAndWait()
            else:
                # Non-blocking speech
                self.speech_queue.put(text)
                if not self.speaking:
                    thread = threading.Thread(target=self._speak_from_queue)
                    thread.daemon = True
                    thread.start()
        except Exception as e:
            print(f"Voice output error: {e}")

    def _speak_from_queue(self):
        """Process speech queue in background thread."""
        self.speaking = True
        while not self.speech_queue.empty():
            text = self.speech_queue.get()
            self.engine.say(text)
            self.engine.runAndWait()
        self.speaking = False

    def set_voice(self, voice_index: int = 0):
        """
        Set voice by index.

        Args:
            voice_index: Index of voice to use
        """
        voices = self.engine.getProperty('voices')
        if 0 <= voice_index < len(voices):
            self.engine.setProperty('voice', voices[voice_index].id)

    def list_voices(self) -> list:
        """List available voices."""
        voices = self.engine.getProperty('voices')
        return [
            {
                "id": voice.id,
                "name": voice.name,
                "languages": voice.languages
            }
            for voice in voices
        ]

    def stop(self):
        """Stop current speech."""
        try:
            self.engine.stop()
        except:
            pass


class VoiceInterface:
    """
    Combined voice interface for input and output.
    """

    def __init__(self):
        self.input = VoiceInput()
        self.output = VoiceOutput()

    def conversation_mode(
        self,
        response_callback: Callable[[str], str],
        stop_event: threading.Event
    ):
        """
        Run conversation mode with voice I/O.

        Args:
            response_callback: Function that takes user input and returns response
            stop_event: Event to signal stop
        """
        print("Voice conversation mode activated.")
        print("Speak to interact. Press Ctrl+C to stop.")

        def handle_speech(text: str):
            print(f"You: {text}")

            # Get response from chatbot
            response = response_callback(text)
            print(f"Assistant: {response}")

            # Speak response
            self.output.speak(response, block=False)

        # Listen continuously
        self.input.listen_continuous(handle_speech, stop_event)


# Singleton instances
_voice_input_instance = None
_voice_output_instance = None

def get_voice_input() -> VoiceInput:
    """Get or create singleton voice input."""
    global _voice_input_instance
    if _voice_input_instance is None:
        _voice_input_instance = VoiceInput()
    return _voice_input_instance

def get_voice_output() -> VoiceOutput:
    """Get or create singleton voice output."""
    global _voice_output_instance
    if _voice_output_instance is None:
        _voice_output_instance = VoiceOutput()
    return _voice_output_instance
