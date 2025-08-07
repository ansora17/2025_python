from deep_translator import GoogleTranslator

def google_trans(messages):
    result = GoogleTranslator(source='auto', target='ko').translate(messages) 
    return result

text = "This was cutting-edge research. We needed a partner that was willing to invest resources to try something new. We looked at all options, but we only trusted building a custom-trained model with OpenAI."

result = google_trans(text)
print(result)

