import sys; sys.path.insert(0, "..")
from muse_video import MuseVideo
prompt = sys.argv[1] if len(sys.argv) > 1 else 'A chef plates ramen in a tiny night kitchen, steam rising, he says "Order up!", sizzling and soft jazz'
print(MuseVideo().text_to_video(prompt, duration=8))
