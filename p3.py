

from collections import Counter


CATALOG = [
    {"name": "Inception",         "category": "Movie", "tags": {"sci-fi", "thriller", "mind-bending", "action"}},
    {"name": "The Notebook",      "category": "Movie", "tags": {"romance", "drama", "emotional"}},
    {"name": "Interstellar",      "category": "Movie", "tags": {"sci-fi", "space", "drama", "emotional"}},
    {"name": "John Wick",         "category": "Movie", "tags": {"action", "thriller", "revenge"}},
    {"name": "The Office",        "category": "Show",  "tags": {"comedy", "workplace", "sitcom"}},
    {"name": "Stranger Things",   "category": "Show",  "tags": {"sci-fi", "mystery", "thriller", "supernatural"}},
    {"name": "Atomic Habits",     "category": "Book",  "tags": {"self-help", "productivity", "psychology"}},
    {"name": "Sapiens",           "category": "Book",  "tags": {"history", "psychology", "non-fiction"}},
    {"name": "Dune",              "category": "Book",  "tags": {"sci-fi", "space", "adventure"}},
    {"name": "Friends",           "category": "Show",  "tags": {"comedy", "sitcom", "romance"}},
    {"name": "The Dark Knight",   "category": "Movie", "tags": {"action", "thriller", "crime"}},
    {"name": "Deep Work",         "category": "Book",  "tags": {"productivity", "self-help", "focus"}},
]

POPULAR_FALLBACK = ["Inception", "Stranger Things", "Atomic Habits"]


def jaccard_similarity(set_a: set, set_b: set) -> float:
    """
    Jaccard similarity = size of intersection / size of union.
    Returns a score between 0 (no overlap) and 1 (identical sets).
    This is the core 'pattern matching' logic of the system.
    """
    if not set_a or not set_b:
        return 0.0
    intersection = set_a & set_b
    union = set_a | set_b
    return len(intersection) / len(union)


def get_recommendations(user_tags: set, catalog: list, top_n: int = 5):
    """
    Score every item in the catalog against the user's interests and
    return the top_n matches sorted by similarity (highest first).
    Ties are broken by how many exact tags matched.
    """
    scored_items = []
    for item in catalog:
        score = jaccard_similarity(user_tags, item["tags"])
        overlap = user_tags & item["tags"]
        if score > 0:
            scored_items.append((item, score, overlap))

    # Sort by similarity score, then by number of overlapping tags
    scored_items.sort(key=lambda x: (x[1], len(x[2])), reverse=True)
    return scored_items[:top_n]


def suggest_related_tags(user_tags: set, catalog: list, top_n: int = 3):
    """
    Simple 'you might also like' logic: look at tags that frequently
    co-occur with the user's chosen tags across the catalog, excluding
    tags the user already picked.
    """
    co_occurring = Counter()
    for item in catalog:
        if item["tags"] & user_tags:
            co_occurring.update(item["tags"] - user_tags)
    return [tag for tag, _ in co_occurring.most_common(top_n)]


def display_recommendations(results, user_tags):
    print("\n" + "=" * 50)
    if not results:
        print("No close matches found for your interests.")
        print("Here are some popular picks to get you started:\n")
        for name in POPULAR_FALLBACK:
            print(f"  - {name}")
    else:
        print(f"Top recommendations based on: {', '.join(sorted(user_tags))}\n")
        for rank, (item, score, overlap) in enumerate(results, start=1):
            match_pct = round(score * 100)
            print(f"{rank}. {item['name']}  ({item['category']})")
            print(f"   Match: {match_pct}%  |  Shared interests: {', '.join(sorted(overlap))}")
    print("=" * 50 + "\n")


def all_available_tags(catalog):
    tags = set()
    for item in catalog:
        tags |= item["tags"]
    return sorted(tags)


def main():
    print("Welcome to the Recommendation System!")
    print("Available interests you can pick from:\n")
    print(", ".join(all_available_tags(CATALOG)))
    print("\nEnter your interests as comma-separated keywords (e.g. 'sci-fi, thriller, action')")

    while True:
        raw_input_text = input("\nYour interests (or type 'quit' to exit): ").strip()
        if raw_input_text.lower() in ("quit", "exit"):
            print("Thanks for using the recommender. Goodbye!")
            break

        if not raw_input_text:
            print("Please enter at least one interest.")
            continue

        # Normalize user input into a clean set of lowercase tags
        user_tags = {tag.strip().lower() for tag in raw_input_text.split(",") if tag.strip()}

        results = get_recommendations(user_tags, CATALOG, top_n=5)
        display_recommendations(results, user_tags)

        related = suggest_related_tags(user_tags, CATALOG)
        if related:
            print(f"You might also be interested in: {', '.join(related)}\n")


if __name__ == "__main__":
    main()