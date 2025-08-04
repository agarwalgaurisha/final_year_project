from typing import List
CRISIS_KEYWORDS:List[str]=["suicdal","suicide","kill myself","want to die","hopeless","worthless","can't go on","give up","no reason to live","ending it all"]
SAFETY_MESSAGE=("it's sound like you are going through very tough time","you are not alone there are want to help you","please consder reaching out to mental health professioanl  or contacting a helpline",
                "USA:998(suicide and crisis helpline)",
           "UK:116 223 "  ,"you matter" )

def contains_crisis_keywords(text:str)->bool:
    text_lower=text.lower()
    return any(keyword in text_lower for keyword in CRISIS_KEYWORDS)