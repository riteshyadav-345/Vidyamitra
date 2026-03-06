import requests
path = r"c:\Users\Ritesh Yadav.DESKTOP-AVVIIOV\OneDrive\Projects\Vidyamitra\sample_resume.pdf"
print("posting", path)
r = requests.post("http://127.0.0.1:8000/resume-analysis", files={"file": open(path, "rb")})
print(r.status_code, r.text)
