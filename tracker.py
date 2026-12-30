def tracker(nights=30):
    if nights<1: raise ValueError("nights must be at least 1")
    rows="".join(f"<tr><td>{n}</td><td></td><td></td><td></td><td>⭐</td></tr>" for n in range(1,nights+1))
    return f"<!doctype html><html><head><meta charset='utf-8'><title>Calm Mornings Tracker</title><style>body{{font-family:Arial;margin:40px}}table{{border-collapse:collapse}}td,th{{border:1px solid #999;padding:10px}}</style></head><body><h1>Calm Mornings Tracker</h1><p>Reward effort and calm responses. This is a family organiser, not medical advice.</p><table><tr><th>Night</th><th>Routine done?</th><th>Toilet try?</th><th>Calm morning words</th><th>Effort star</th></tr>{rows}</table></body></html>"
if __name__=="__main__": open("tracker.html","w",encoding="utf-8").write(tracker()); print("Wrote tracker.html")
