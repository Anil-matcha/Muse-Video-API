import sys; sys.path.insert(0, "..")
from muse_video import MuseVideo
# Reference media by order in the prompt: @Image1, @Image2 ... @Audio1 ...
image, audio = sys.argv[1], sys.argv[2]
prompt = '@Image1 walks through a neon market and speaks in the voice of @Audio1: "We made it."'
print(MuseVideo().reference_to_video(prompt, images=[image], audios=[audio], duration=8))
