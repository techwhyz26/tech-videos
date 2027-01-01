"""Fix round for artemis-crawler-driver after looking at the frames."""
import json

import footage_artemis_crawler_driver as f

p = f.VID / "spec.json"
s = json.loads(p.read_text(encoding="utf-8"))
M = f"videos/{f.SLUG}/media/"
sh = [sc["props"]["shots"] for sc in s["scenes"]]
sh[2][1].update(text="Training at 22.", mark="22.")
sh[4][1]["steady"] = sh[4][2]["steady"] = True                        # old film: already soft, so no zoom
sh[7][1]["big"][0]["hide"] = ["hill"]                                  # "a" was missing in "with a rocket"
sh[8][0].pop("look", None)                                             # the film look made the name tag unreadable
sh[8][0]["steady"] = sh[8][1]["steady"] = True
sh[10][2] = {"kind": "photo", "src": M + "ksc-2014-2917.jpg", "on": "tortoise", "focus": "42% 50%", "move": "left"}
sh[12][1].update(src=M + "a3-crew.mp4", start=0.2)                     # darker, so the letters can be read
sh[6][0].update(src=M + "a3-flag.mp4", start=1.8)                      # a driver under John Giles's name tag looked like him
cta = next(x for x in sh[13] if x["kind"] == "cta")
cta["on"] = "Comment"
sh[13][:] = [{"kind": "split", "srcs": [M + "t-walk.mp4", M + "a3-front.mp4"], "labels": ["Tortoise", "Rocket"]}, cta,
             {"kind": "video", "src": M + "a3-leave.mp4", "on": "because", "start": 1.0}]
# second round
sh[4][2].update(src=M + "old-cab.mp4", start=0.3)                      # the man was only a blur
sh[12][1].update(src=M + "shoes.mp4", start=3.0, lines=["SLOWER", "THAN YOU"], on2=["slower", "than"])  # THAN and YOU touched the edges
sh[13][0].update(starts=[2.6, 0.2], focuses=["50% 85%", "50% 80%"])    # the tortoise's head and the crawler in view
s["boards"]["race"]["items"][2]["src"] = M + "card-track.jpg"
p.write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding="utf-8")
print(f.base.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", 1, "-i", f.MEDIA / "a3-men.mp4", "-frames:v", "1", "-vf", "crop=1080:1130:0:250", "-q:v", "2",
                  f.MEDIA / "card-track.jpg"]), "done")
