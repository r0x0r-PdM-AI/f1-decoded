"""Shared configuration for F1 Decoded."""

import os

# The season the site fetches, stores and serves. One value for the fetcher,
# the database queries and the seed, so they can never disagree.
# Defaults to 2026, the season that f1_data.py's driver lineup describes.
# To move to a new season: update the lineup in f1_data.py, then set F1_SEASON.
SEASON = int(os.environ.get("F1_SEASON", "2026"))
