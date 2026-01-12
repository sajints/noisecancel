from pedalboard import Pedalboard, NoiseGate, Compressor, LoadAudio
from pedalboard.io import AudioFile

# Define the noise gate
board = Pedalboard([NoiseGate(threshold_db=-40, release_ms=250)])

# Load the audio file
with AudioFile("noisy_audio.wav").read() as f:
    audio = f.read(f.frames)

# Process the audio
processed_audio = board(audio, f.samplerate)

# Save the processed audio
with AudioFile("enhanced_audio.wav", "w", f.samplerate, f.num_channels) as f:
    f.write(processed_audio)