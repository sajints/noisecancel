import librosa
import numpy as np

# Load the audio
audio, sr = librosa.load("noisy_audio.wav", sr=None)

# Compute the STFT (Short-Time Fourier Transform)
stft = librosa.stft(audio)

# Estimate the noise spectrum (e.g., from the first 100 frames)
noise_spectrum = np.mean(np.abs(stft[:, :100]), axis=1, keepdims=True)

# Subtract the noise
clean_stft = stft - noise_spectrum

# Convert back to the time domain
clean_audio = librosa.istft(clean_stft)

# Save the enhanced audio
librosa.output.write_wav("enhanced_audio.wav", clean_audio, sr)