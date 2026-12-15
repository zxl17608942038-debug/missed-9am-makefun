import os
ENTRY='Sorry I missed the 9am call: I joined at 9:00 sharp in my dream and presented beautifully. Reality had no invite.'
os.makedirs("/output",exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(ENTRY+"\n")
