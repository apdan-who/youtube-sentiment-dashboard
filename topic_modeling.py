from gensim import corpora
from gensim.models import LdaModel


def get_topics(texts):

    texts = [t.split() for t in texts]

    dictionary = corpora.Dictionary(texts)

    corpus = [dictionary.doc2bow(text) for text in texts]

    lda = LdaModel(
        corpus=corpus,
        id2word=dictionary,
        num_topics=3,
        passes=15
    )

    topics = lda.print_topics(num_words=5)

    return topics