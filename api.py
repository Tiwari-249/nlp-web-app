import paralleldots
paralleldots.set_api_key('682edd7806a8e4a84c97e2392a91cb76eac5e711')

def ner(text):
    ner = paralleldots.ner(text)
    return ner