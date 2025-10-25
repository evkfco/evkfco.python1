"""
Simple Random Music Recommender (standalone, no user tracking)

Usage: run this script and use the interactive menu to get random
music recommendations. The program stores songs in a local CSV file
`songs.csv` (created with sample data on first run).

This script uses only the Python standard library so it can be
converted into a single executable (Windows) using PyInstaller.
"""
from __future__ import annotations

import csv
import os
import random
import sys
from dataclasses import dataclass, asdict
from typing import List, Dict

DATA_FILE = os.path.join(os.path.dirname(__file__), "songs.csv")


@dataclass
class Song:
	title: str
	artist: str
	genre: str = ""
	year: str = ""

	@classmethod
	def from_dict(cls, d: Dict[str, str]) -> "Song":
		return cls(title=d.get("title", "").strip(),
				   artist=d.get("artist", "").strip(),
				   genre=d.get("genre", "").strip(),
				   year=d.get("year", "").strip())


def ensure_data_file(path: str) -> None:
	"""Create the CSV with sample data if it doesn't exist."""
	if os.path.exists(path):
		return

	sample = [
		Song("Bohemian Rhapsody", "Queen", "Rock", "1975"),
		Song("Billie Jean", "Michael Jackson", "Pop", "1982"),
		Song("Take Five", "The Dave Brubeck Quartet", "Jazz", "1959"),
		Song("Imagine", "John Lennon", "Rock", "1971"),
		Song("Blinding Lights", "The Weeknd", "Pop", "2019"),
		Song("Shape of You", "Ed Sheeran", "Pop", "2017"),
		Song("Smells Like Teen Spirit", "Nirvana", "Rock", "1991"),
		Song("Lose Yourself", "Eminem", "Hip-Hop", "2002"),
		Song("Clair de Lune", "Claude Debussy", "Classical", "1905"),
		Song("HUMBLE.", "Kendrick Lamar", "Hip-Hop", "2017"),
	]

	save_songs(path, sample)


def load_songs(path: str) -> List[Song]:
	songs: List[Song] = []
	if not os.path.exists(path):
		return songs

	with open(path, newline="", encoding="utf-8") as f:
		reader = csv.DictReader(f)
		for row in reader:
			# Basic sanity: skip empty rows
			if not row.get("title") and not row.get("artist"):
				continue
			songs.append(Song.from_dict(row))
	return songs


def save_songs(path: str, songs: List[Song]) -> None:
	fieldnames = ["title", "artist", "genre", "year"]
	with open(path, "w", newline="", encoding="utf-8") as f:
		writer = csv.DictWriter(f, fieldnames=fieldnames)
		writer.writeheader()
		for s in songs:
			writer.writerow(asdict(s))


def recommend_random(songs: List[Song], count: int = 1) -> List[Song]:
	if not songs:
		return []
	count = max(1, min(count, len(songs)))
	return random.sample(songs, count)


def list_songs(songs: List[Song]) -> None:
	if not songs:
		print("No songs in the database.")
		return
	print(f"Total songs: {len(songs)}")
	for i, s in enumerate(songs, start=1):
		print(f"{i}. {s.title} — {s.artist} ({s.genre or 'Unknown'}, {s.year or 'Year'})")


def add_song_interactive(songs: List[Song]) -> None:
	print("Add a new song (leave title empty to cancel)")
	title = input("Title: ").strip()
	if not title:
		print("Canceled.")
		return
	artist = input("Artist: ").strip() or "Unknown"
	genre = input("Genre (optional): ").strip()
	year = input("Year (optional): ").strip()
	songs.append(Song(title=title, artist=artist, genre=genre, year=year))
	save_songs(DATA_FILE, songs)
	print(f"Saved: {title} — {artist}")


def remove_song_interactive(songs: List[Song]) -> None:
	list_songs(songs)
	if not songs:
		return
	try:
		idx = int(input("Enter number to remove (0 to cancel): "))
	except ValueError:
		print("Invalid input.")
		return
	if idx <= 0 or idx > len(songs):
		print("Canceled or out of range.")
		return
	removed = songs.pop(idx - 1)
	save_songs(DATA_FILE, songs)
	print(f"Removed: {removed.title} — {removed.artist}")


def interactive_menu() -> None:
	ensure_data_file(DATA_FILE)
	songs = load_songs(DATA_FILE)

	menu = (
		"\nRandom Music Recommender\n"
		"1) Recommend one random song\n"
		"2) Recommend multiple songs\n"
		"3) List songs\n"
		"4) Add song\n"
		"5) Remove song\n"
		"6) Quit\n"
	)

	while True:
		print(menu)
		choice = input("Choose an option (1-6): ").strip()
		if choice == "1":
			rec = recommend_random(songs, 1)
			if not rec:
				print("No songs available. Add some first.")
			else:
				s = rec[0]
				print(f"Recommendation: {s.title} — {s.artist} ({s.genre or 'Unknown'})")
		elif choice == "2":
			try:
				n = int(input("How many recommendations? ").strip())
			except ValueError:
				print("Invalid number.")
				continue
			recs = recommend_random(songs, n)
			if not recs:
				print("No songs available.")
			else:
				print("Recommendations:")
				for s in recs:
					print(f"- {s.title} — {s.artist} ({s.genre or 'Unknown'})")
		elif choice == "3":
			list_songs(songs)
		elif choice == "4":
			add_song_interactive(songs)
		elif choice == "5":
			remove_song_interactive(songs)
		elif choice == "6":
			print("Goodbye!")
			break
		else:
			print("Please choose a valid option.")


def main(argv: List[str] | None = None) -> int:
	argv = argv if argv is not None else sys.argv[1:]
	# Quick CLI: allow `--recommend N` and `--list`
	if not argv:
		interactive_menu()
		return 0

	# Non-interactive options
	if "--list" in argv:
		ensure_data_file(DATA_FILE)
		songs = load_songs(DATA_FILE)
		list_songs(songs)
		return 0

	if "--recommend" in argv:
		try:
			i = argv.index("--recommend")
			n = 1
			if i + 1 < len(argv):
				n = int(argv[i + 1])
		except Exception:
			n = 1
		ensure_data_file(DATA_FILE)
		songs = load_songs(DATA_FILE)
		recs = recommend_random(songs, n)
		if not recs:
			print("No songs available.")
			return 1
		for s in recs:
			print(f"{s.title} — {s.artist} ({s.genre or 'Unknown'})")
		return 0

	# Unknown args: show usage
	print(__doc__)
	return 1


if __name__ == "__main__":
	raise SystemExit(main())

