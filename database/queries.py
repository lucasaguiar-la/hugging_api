
def ALL_PHRASES():
    return """
        SELECT * 
        FROM phrases;
    """

def RANDOM_PHRASE():
    return """
        SELECT phrase 
        FROM phrases 
        WHERE used = false
        ORDER BY RANDOM() 
        LIMIT 1;
    """

def USED_PHRASES(phrase):
    return f"""
        UPDATE phrases 
        SET used = true 
        WHERE phrase = '{phrase[0]}';
    """