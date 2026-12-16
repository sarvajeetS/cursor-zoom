import json
import subprocess


with open("output/events.json") as f:
    events = json.load(f)

click=events[0]
start=click["time"] -0.5
end=click["time"] + 2
x=click["x"]
y=click["y"]

filter_text =(
     f"zoompan=z='if(between(in_time,{start},{end}),2,1)'"
     f":x='min(max({x}-iw/zoom/2,0),iw-iw/zoom)'"
     f":y='min(max({y}-ih/zoom/2,0),ih-ih/zoom)'"
     ":d=1:s=1280x720"
     
)

subprocess.run(
    ["ffmpeg", "-y", "-i", "output/demo4.webm", "-vf", filter_text, "output/demo4.mp4"], 
       check=True
)

