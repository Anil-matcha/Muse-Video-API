import sys; sys.path.insert(0, "..")
from muse_video import MuseVideo
video, prompt = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "Continue the shot as the camera pulls back to reveal the whole city"
print(MuseVideo().video_extend(video, prompt, duration=8))
