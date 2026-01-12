from df.enhance import enhance, init_df, load_audio, save_audio
import librosa
import soundfile as sf
from pydub import AudioSegment


def convert_mp3_to_wav(input_mp3_path: str, output_wav_path: str = "temp_input.wav"):
    audio, sr = librosa.load(input_mp3_path, sr=48000)  # Force 48kHz
    sf.write(output_wav_path, audio, sr)
    return output_wav_path

def cancelnoisewithdeepfilter(audio_path: str) -> str:
    # Convert MP3 to WAV first (if needed)
    if audio_path.endswith(".mp3"):
        audio_path = convert_mp3_to_wav(audio_path)   
    
    # Load the model
    model, df_state, _ = init_df()

    # Load the noisy audio
    #audio_path = "noisy_audio.wav"
    audio, _ = load_audio(audio_path, sr=df_state.sr())

    # Enhance the audio
    enhanced = enhance(model, df_state, audio)
    # filename = audio_path.filename
    enhanced_audio_path = "enhanced_audio.wav"
    # Save the enhanced audio
    save_audio(enhanced_audio_path, enhanced, df_state.sr())
    return enhanced_audio_path

def convert_wav_to_mp3(input_wav_path: str, output_mp3_path: str = "enhanced_audio.mp3"):
    audio = AudioSegment.from_wav(input_wav_path)
    audio.export(output_mp3_path, format="mp3", bitrate="192k")
    return output_mp3_path