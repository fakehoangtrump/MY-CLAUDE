# Technical QA Commands & 100-Point Rubric

## PowerShell Diagnostic Commands (Replace `NUL` with `/dev/null` on macOS/Linux)
```powershell
ffprobe -v error -show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels:format=duration,size,bit_rate -of json "final.mp4"
ffmpeg -hide_banner -i "final.mp4" -vf "blackdetect=d=0.1:pix_th=0.10" -an -f null NUL
ffmpeg -hide_banner -i "final.mp4" -vf "freezedetect=n=-60dB:d=1.0" -an -f null NUL
ffmpeg -hide_banner -i "final.mp4" -af "ebur128=peak=true" -vn -f null NUL
ffmpeg -hide_banner -i "final.mp4" -af astats=metadata=0 -vn -f null NUL
ffmpeg -v error -i "final.mp4" -f null NUL
ffmpeg -i "final.mp4" -vf "fps=1,scale=180:-1,tile=8x6" -frames:v 1 "phone_contact.png"
```

## 100-Point Evidence Rubric
| Area | Item | Pts | Evidence Required |
|---|---|---:|---|
| **Technical (30)** | Spec conformance | 6 | `ffprobe` matches platform preset |
| | File integrity | 6 | `0` decode errors, `0` unplanned black/freeze hits |
| | Audio quality | 8 | `ebur128` & `astats` within target; clear voice over music |
| | Sync | 4 | `>= 3` spot checks within tolerance (`<= 150–200 ms`) |
| | Safe area & readability | 6 | Viewed frames inside safe zone and legible at phone scale |
| **Accuracy & Honesty (20)** | Claims sourced | 10 | Every claim maps to `claims_register.csv` primary/official source |
| | No fabrication | 5 | Real/local demos or clearly labelled illustrations |
| | Disclosure decision | 5 | AI-disclosure decision recorded with reasoning |
| **Creative (30)** | Hook | 6 | Clear payoff or curiosity in `0–2 s` |
| | Story clarity | 6 | Sound-off & sound-only tests pass; 1 clear takeaway |
| | Visual relevance & variety | 6 | Visuals map to narration; cut cadence meets target |
| | Motion & transitions | 4 | Smooth, purposeful, glitch-free in viewed frames |
| | Typography & captions | 4 | Correct fonts render; emphasis highlights; readable |
| | Ending | 4 | Clean visual & audio resolution |
| **Brand (10)** | Style Profile / Brand Lock | 10 | Viewed frames match `style_profile.md` & consistent source labels |
| **Compliance & Delivery (10)** | Licences | 5 | Saved proofs & credits for every asset |
| | Delivery package | 5 | All artifacts, logs, `requirements_lock.md`, and backup complete |
