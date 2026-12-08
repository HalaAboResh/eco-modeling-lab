
from pathlib import Path

PAPERS = {
    "2005.11401v4.pdf": {
        "title": "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks",
        "authors": "Lewis et al.",
        "year": 2020
    },

    "anomaly.pdf": {
        "title": "Anomaly Detection: A Survey",
        "authors": "Chandola, Banerjee & Kumar",
        "year": 2009
    },

    "envhper00436-0331.pdf": {
        "title": "Indirect Health Effects of Relative Humidity in Indoor Environments",
        "authors": "Arundel et al.",
        "year": 1986
    },

    "paper.pdf": {
        "title": "DeepLog: Anomaly Detection and Diagnosis from System Logs through Deep Learning",
        "authors": "Du et al.",
        "year": 2017
    }
}


def get_paper_info(filename):

    if filename in PAPERS:
        return PAPERS[filename]

    if filename.startswith("eScholarship"):
        return {
            "title": "The National Human Activity Pattern Survey (NHAPS)",
            "authors": "Klepeis et al.",
            "year": 2001
        }

    return {
        "title": Path(filename).stem,
        "authors": "Unknown",
        "year": None
    }
