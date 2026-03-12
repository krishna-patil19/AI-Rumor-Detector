from services.tavily_search import tavily_search


def research_claim(claim):

    evidence = tavily_search(claim)

    filtered_evidence = []

    trusted_domains = [
        "bbc",
        "reuters",
        "cnn",
        "techcrunch",
        "theverge",
        "forbes",
        "bloomberg",
        "nytimes"
    ]

    for e in evidence:

        url = e["url"].lower()

        for domain in trusted_domains:
            if domain in url:
                filtered_evidence.append(e)
                break

    # fallback if none found
    if len(filtered_evidence) == 0:
        filtered_evidence = evidence[:5]

    return filtered_evidence