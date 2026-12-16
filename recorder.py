import json
from os import link
import time
from playwright.sync_api import sync_playwright

size = {"width":1280, "height":720}

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport=size)
    page.goto("https://playwright.dev/python/")

    page.screencast.start(path="output/demo4.webm", size=size)
    start = time.monotonic()
    page.screencast.show_actions() #shows cursor on the screencast
    page.wait_for_timeout(1000)

    events=[]
    

    link= page.get_by_role("link", name="Get started")
    box = link.bounding_box()
    seconds= time.monotonic() - start 
    events.append({
        "time": seconds,
        "x":box["x"] + box["width"]/2,
        "y":box["y"] + box["height"]/2,
    })
    link.click()
 
    page.wait_for_timeout(2000)
     
    with open("output/events.json", "w") as f:
        json.dump(events, f, indent=2)
    print("events:", events)
    page.screencast.stop()
    browser.close()