import sys; sys.path.insert(0, "..")
from muse_video import MuseVideo
video, prompt = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "Change the scene to a snowy evening, keep the motion"
print(MuseVideo().video_edit(video, prompt))
