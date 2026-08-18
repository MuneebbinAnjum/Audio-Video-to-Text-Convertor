import whisper      # import the openai library whsiper

model = whisper.load_model("base")    # use load_model method and pass the name of model you wanna use inside the paranthesis

result = model.transcribe("Song.mp4") # using transcribe method pass the name of the audio/video file 

print(result["text"]) #print the results