from scipy import signal
import numpy as np
import soundfile as sf

# Load the audio
audio, sr = sf.read("noisy_audio.wav")

# Design a high-pass filter
b, a = signal.butter(5, 1000 / (sr / 2), btype='highpass')

# Apply the filter
filtered_audio = signal.lfilter(b, a, audio)

# Save the filtered audio
sf.write("enhanced_audio.wav", filtered_audio, sr)