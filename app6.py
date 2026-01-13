import google.generativeai as genai

genai.configure(api_key="AIzaSyA1jcCA8NyARNFwRaXL3u77qikJFDtw6Jc")
for m in genai.list_models():
    print(m.name)    