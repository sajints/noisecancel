from speechbrain.pretrained import SepformerSeparation

# Load pre-trained speech enhancement model
enhancer = SepformerSeparation.from_hparams(
    source="speechbrain/sepformer-wsj08-mdx", 
    savedir="pretrained_models/sepformer-wsj08-mdx"
)

# Enhance audio
enhanced_audio = enhancer.separate_file("noisy_audio.wav")

# Save enhanced audio
enhanced_audio.save("enhanced_audio.wav")