import sys; sys.path.insert(0, "..")
from muse_video import MuseVideo
image, prompt = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "She turns to the camera and smiles, wind in her hair"
print(MuseVideo().image_to_video(image, prompt, duration=5))
