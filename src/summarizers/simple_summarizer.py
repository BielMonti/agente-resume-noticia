import re
from heapq import nlargest

def summarize_text(text, ratio=0.3):
    # Divide o texto em frases
    sentences = re.split(r'(?<=[.!?]) +', text)

    # Conta frequência das palavras
    words = re.findall(r'\w+', text.lower())
    freq = {}
    for word in words:
        if len(word) > 2:  # ignora palavras muito curtas
            freq[word] = freq.get(word, 0) + 1

    # Calcula o score de cada frase
    sentence_scores = {}
    for sent in sentences:
        score = 0
        for word in freq:
            if word in sent.lower():
                score += freq[word]
        sentence_scores[sent] = score

    # Número de frases no resumo
    n_sentences = max(1, int(len(sentences) * ratio))

    # Seleciona as frases mais relevantes
    best_sentences = nlargest(n_sentences, sentence_scores, key=sentence_scores.get)

    # Mantém a ordem original do texto
    summary = ' '.join([s for s in sentences if s in best_sentences])
    return summary
