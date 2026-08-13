import speech_recognition as sr
from openai import OpenAI, AsyncOpenAI
from dotenv import load_dotenv
import asyncio
from openai.helpers import LocalAudioPlayer


load_dotenv()

openai = OpenAI()
asyncopenai = AsyncOpenAI()


async def tts(speech: str):
    async with asyncopenai.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",
        voice="coral",
        instructions="Speak in a cheerful and positive tone.",
        input=speech,
        response_format="pcm"
    ) as response:
        await LocalAudioPlayer().play(response)


def main():

    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 2
        r.adjust_for_ambient_noise(source)

        SYSTEM_PROMPT = """
        You are an expert voice agent and you are given a transcript
        of what the user said in voice.
        You will need to respond as a voice agent because whatever
        you say will be converted back to audio using AI and played
        back to the user.
        """

        messages = [{"role": "system","content": SYSTEM_PROMPT}]

        while True:
            print("\nSpeak Something...")
            audio = r.listen(source)
            print("Processing Audio ... (STT)")
            try:
                stt = r.recognize_google(audio)
            except sr.UnknownValueError:
                print("Sorry, I couldn't understand you.")
                continue
            except sr.RequestError as e:
                print(f"Speech recognition error: {e}")
                continue

            print(f"You said: {stt}")


            # Exit condition
            if stt.lower() in ["exit", "quit", "stop", "bye"]:
                print("Goodbye!")
                break


            # Add user message
            messages.append({"role": "user","content": stt})


            # LLM
            response = openai.chat.completions.create(
                model="gpt-4.1-mini",
                messages=messages
            )


            ai_message = response.choices[0].message.content

            print(f"AI: {ai_message}")


            # Add AI response to conversation history
            messages.append({"role": "assistant","content": ai_message})


            # TTS
            asyncio.run(tts(ai_message))


if __name__ == "__main__":
    main()