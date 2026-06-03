"""
Project 3 - AI Recommendation Logic
A simple content-based movie recommender built on pure similarity logic.

Pipeline (IPO):
    Input   -> ask the user which genres they like and rate each one
    Process -> turn those ratings into a "taste profile" vector and compare it
               to every movie using cosine similarity
    Output  -> show the top matches, sorted by similarity score

No machine learning libraries here - the whole thing is just math on plain
Python dictionaries, so you can follow exactly why each movie was suggested.
"""

import math


# ---------------------------------------------------------------------------
# 1. The catalogue
# ---------------------------------------------------------------------------
# Each movie is described by the genre "tags" that apply to it. The whole
# recommendation idea is built on these tags: a movie is just the set of
# things it is about, and a user is just the set of things they like.

MOVIES = [
    {"title": "Inception",                "genres": ["sci-fi", "thriller", "action"]},
    {"title": "The Dark Knight",          "genres": ["action", "thriller", "crime"]},
    {"title": "Interstellar",             "genres": ["sci-fi", "drama", "adventure"]},
    {"title": "The Notebook",             "genres": ["romance", "drama"]},
    {"title": "La La Land",               "genres": ["romance", "drama", "musical"]},
    {"title": "Mad Max: Fury Road",       "genres": ["action", "adventure", "sci-fi"]},
    {"title": "The Conjuring",            "genres": ["horror", "thriller"]},
    {"title": "Get Out",                  "genres": ["horror", "thriller", "mystery"]},
    {"title": "Toy Story",                "genres": ["animation", "comedy", "family"]},
    {"title": "Up",                       "genres": ["animation", "adventure", "family"]},
    {"title": "The Hangover",             "genres": ["comedy"]},
    {"title": "Superbad",                 "genres": ["comedy"]},
    {"title": "Gone Girl",                "genres": ["thriller", "mystery", "crime"]},
    {"title": "Knives Out",               "genres": ["mystery", "comedy", "crime"]},
    {"title": "Avengers: Endgame",        "genres": ["action", "adventure", "sci-fi"]},
    {"title": "Pride and Prejudice",      "genres": ["romance", "drama"]},
    {"title": "A Quiet Place",            "genres": ["horror", "sci-fi", "thriller"]},
    {"title": "Coco",                     "genres": ["animation", "musical", "family"]},
    {"title": "The Grand Budapest Hotel", "genres": ["comedy", "adventure", "drama"]},
    {"title": "Blade Runner 2049",        "genres": ["sci-fi", "drama", "mystery"]},
]

# Pull out every genre that appears anywhere in the catalogue. This becomes the
# list of "axes" we measure both movies and users on.
ALL_GENRES = sorted({genre for movie in MOVIES for genre in movie["genres"]})


# ---------------------------------------------------------------------------
# 2. Turning things into vectors
# ---------------------------------------------------------------------------
# To compare a user with a movie we put them in the same space: one number per
# genre. A movie scores 1 for a genre it has and 0 for one it doesn't. A user
# scores however highly they rated that genre.

def movie_vector(movie):
    """Binary vector for a movie: 1 if it has the genre, else 0."""
    return {genre: (1 if genre in movie["genres"] else 0) for genre in ALL_GENRES}


def build_user_profile(ratings):
    """
    Build the user's taste vector from their genre ratings.

    `ratings` looks like {"sci-fi": 5, "comedy": 2}. Genres the user never
    mentioned are treated as 0 (no interest), so the profile lines up with the
    movie vectors axis for axis.
    """
    return {genre: ratings.get(genre, 0) for genre in ALL_GENRES}


# ---------------------------------------------------------------------------
# 3. The similarity score (cosine similarity)
# ---------------------------------------------------------------------------
# Cosine similarity measures the ANGLE between two vectors, not their length.
# That is exactly what we want: someone who rates everything 5 and someone who
# rates everything 1 have the same *taste*, just different enthusiasm, so they
# should match the same movies. The score lands between 0 (nothing in common)
# and 1 (pointing the exact same direction).

def cosine_similarity(vec_a, vec_b):
    dot = sum(vec_a[g] * vec_b[g] for g in ALL_GENRES)
    mag_a = math.sqrt(sum(v * v for v in vec_a.values()))
    mag_b = math.sqrt(sum(v * v for v in vec_b.values()))

    if mag_a == 0 or mag_b == 0:        # avoid dividing by zero
        return 0.0
    return dot / (mag_a * mag_b)


# ---------------------------------------------------------------------------
# 4. The recommendation engine
# ---------------------------------------------------------------------------

def recommend(ratings, top_n=5):
    """
    Score every movie against the user profile and return the best matches.

    Returns a list of (movie, score) tuples, highest score first. Movies that
    have nothing in common with the user (score 0) are dropped - no point
    recommending something the logic can't justify.
    """
    profile = build_user_profile(ratings)

    scored = []
    for movie in MOVIES:
        score = cosine_similarity(profile, movie_vector(movie))
        if score > 0:
            scored.append((movie, score))

    # sort by score, highest first
    scored.sort(key=lambda pair: pair[1], reverse=True)
    return scored[:top_n]


# ---------------------------------------------------------------------------
# 5. Talking to the user (Input + Output phases)
# ---------------------------------------------------------------------------

def ask_for_ratings():
    """
    Walk the user through the genres and collect a 1-5 rating for each one.
    Pressing Enter (or anything that isn't 1-5) just skips that genre.
    """
    print("Rate how much you like each genre from 1 (meh) to 5 (love it).")
    print("Press Enter to skip a genre you don't care about.\n")

    ratings = {}
    for genre in ALL_GENRES:
        answer = input(f"  {genre:<12}: ").strip()
        if answer in {"1", "2", "3", "4", "5"}:
            ratings[genre] = int(answer)
    return ratings


def show_recommendations(results):
    """Print the recommended movies with a friendly match percentage."""
    print("\n" + "=" * 45)
    print("           RECOMMENDED FOR YOU")
    print("=" * 45)

    if not results:
        print("Couldn't find a match - try rating a few genres next time!")
        return

    for rank, (movie, score) in enumerate(results, start=1):
        match = round(score * 100)
        genres = ", ".join(movie["genres"])
        print(f"{rank}. {movie['title']}  ({match}% match)")
        print(f"   genres: {genres}")


def main():
    print("=" * 45)
    print("        AI MOVIE RECOMMENDER")
    print("        DecodeLabs - Batch 2026")
    print("=" * 45)

    ratings = ask_for_ratings()

    if not ratings:
        print("\nYou didn't rate anything, so I have nothing to go on!")
        return

    results = recommend(ratings, top_n=5)
    show_recommendations(results)


if __name__ == "__main__":
    main()
