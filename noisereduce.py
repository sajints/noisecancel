import noisereduce as nr
import librosa

# Load the audio
audio, sr = librosa.load("noisy_audio.wav", sr=None)

# Reduce noise
reduced_noise = nr.reduce_noise(y=audio, sr=sr)

# Save the enhanced audio
librosa.output.write_wav("enhanced_audio.wav", reduced_noise, sr)