# Project 3 - AI Recommendation Logic

My third project for the DecodeLabs internship. The goal was to build a simple
recommendation system that takes a user's preferences and suggests items that
actually match them - not random picks, but matches I can explain.

I went with a **movie recommender**. You tell it which genres you like (and how
much), and it ranks the movies by how close they are to your taste using a
**similarity score**.

## How it works

I followed the IPO framework from the project slides:

- **Input** - ask the user to rate each genre from 1 to 5 (skipping the ones
  they don't care about).
- **Process** - turn those ratings into a "taste vector" and compare it against
  every movie using **cosine similarity**.
- **Output** - show the top 5 matches, each with a match percentage so you can
  see *why* it was recommended.

### Why cosine similarity?

Every movie is described by its genres, so I represent both the movies and the
user as vectors with one slot per genre. Cosine similarity measures the *angle*
between two vectors instead of their length, which is exactly what I wanted: a
person who rates everything 5 and a person who rates everything 1 have the same
taste (just different enthusiasm), so they should get the same recommendations.
The score comes out between 0 (nothing in common) and 1 (a perfect match).

```
score = (A · B) / (|A| × |B|)
```

It's all plain Python math on dictionaries, so nothing is hidden - you can
trace every recommendation back to the genres it shares with you.

## How to run

```bash
python3 recommender.py
```

No libraries to install - it only uses Python's built-in `math` module.

## Example

If I rate **sci-fi** and **action** highly, I get back:

```
1. Mad Max: Fury Road  (99% match)
   genres: action, adventure, sci-fi
2. Avengers: Endgame  (99% match)
   genres: action, adventure, sci-fi
3. Inception  (71% match)
   genres: sci-fi, thriller, action
```

And if I rate **romance** and **drama** highly instead, it switches completely
and recommends *The Notebook*, *Pride and Prejudice* and *La La Land*. Same
engine, totally different results - which is the whole point of personalization.

## What I learned

- How to represent items and users in the same vector space so they can be
  compared directly.
- That cosine similarity is a clean way to match "taste" because it ignores how
  strongly someone rates and focuses on *what* they like.
- Why content-based recommendation is really just pattern matching - find the
  overlap between what the user wants and what each item offers, then rank it.
