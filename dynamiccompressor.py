from pyCompressor import compressor
import soundfile as sf

# Load audio file
audio_path = "input_audio.wav"
audio, sr = sf.read(audio_path)

# Apply dynamic range compression
compressed_audio = compressor.compress(audio, sr)

# Save compressed audio
sf.write("compressed_audio.wav", compressed_audio, sr)