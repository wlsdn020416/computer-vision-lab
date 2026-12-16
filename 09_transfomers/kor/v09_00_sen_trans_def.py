from deep_translator import MyMemoryTranslator

def trans_en_to_ko(sentence):
    """
    주어진 영어 문장 -> 한국어 번역 함수
    """
    # translated_sen = GoogleTranslator(source='en', target='ko').translate(sentence) 
    translated_sen = MyMemoryTranslator(source = 'en-US', target= 'ko-KR').translate(sentence)
    
    return translated_sen

def trans_ko_to_en(sentence):
    """
    주어진 한국어 문장 -> 영어 번역 함수
    """
    # translated_sen = GoogleTranslator(source='en', target='ko').translate(sentence) 
    translated_sen = MyMemoryTranslator(source = 'ko-KR', target= 'en-US').translate(sentence)
    
    return translated_sen