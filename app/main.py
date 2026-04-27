from fastapi import FastAPI, File, UploadFile
from parsePDF import extract_text_from_pdf
from agents.profile_extractor import extract_profile_info 

app = FastAPI()
@app.post("/screenprofile/")
async def screen_profile(file: UploadFile = File(...)):
    # Extract text from the uploaded PDF
    text = extract_text_from_pdf(file)
    
    # Extract profile information
    profile_info = extract_profile_info(text)
    
    return profile_info