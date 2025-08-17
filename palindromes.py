def solve(phrases: list):
    result = []
    for phrase in phrases:
        unspace_phrase = phrase.replace(' ', '')
        if unspace_phrase == unspace_phrase[::-1]:
            result.append(phrase)
    return result