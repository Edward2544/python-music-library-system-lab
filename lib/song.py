#!/usr/bin/env python3

class Song:
    # Class attributes shared by every Song
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        # Each class method runs when a new song is created
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artist_count(artist)

    @classmethod
    def add_song_to_count(cls):
        # Increment the total number of songs
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # Only add genres we haven't seen yet
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Only add artists we haven't seen yet
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        # Increment this genre's count, starting at 1 if it's new
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artist_count(cls, artist):
        # Increment this artist's count, starting at 1 if it's new
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1