class Song:
    def __init__(self, song_id, title, artist, genre, duration, rating):
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.genre = genre
        self.duration = duration
        self.rating = rating

    def __str__(self):
        return (
            f"{self.song_id} | {self.title} | {self.artist} | "
            f"{self.genre} | {self.duration}s | Rating: {self.rating}"
        )

    def __repr__(self):
        return f"Song({self.song_id}, '{self.title}', '{self.artist}', '{self.genre}', {self.duration}, {self.rating})"

    def to_dict(self):
        return {
            "song_id": self.song_id,
            "title": self.title,
            "artist": self.artist,
            "genre": self.genre,
            "duration": self.duration,
            "rating": self.rating,
        }


songs = [
    # Core Original Dataset (101 - 112)
    Song(101, "Company", "Drake", "Hip-Hop", 247, 4.7),
    Song(102, "goosebumps", "Travis Scott", "Hip-Hop", 243, 4.8),
    Song(103, "Feels Like Summer", "Childish Gambino", "R&B", 237, 4.6),
    Song(104, "Make It To The Morning", "PARTYNEXTDOOR", "R&B", 193, 4.5),
    Song(105, "Hours In Silence", "Drake", "R&B", 228, 4.8),
    Song(106, "Cameras / Good Ones Go", "Drake", "Hip-Hop", 446, 4.7),
    Song(107, "Marvins Room", "Drake", "R&B", 257, 4.9),
    Song(108, "90210", "Travis Scott", "Hip-Hop", 339, 4.8),
    Song(109, "Redbone", "Childish Gambino", "R&B", 326, 4.6),
    Song(110, "Die For You", "The Weeknd", "R&B", 260, 4.7),
    Song(111, "Passionfruit", "Drake", "R&B", 298, 4.6),
    Song(112, "SICKO MODE", "Travis Scott", "Hip-Hop", 312, 4.8),

   
    Song(113, "HUMBLE.", "Kendrick Lamar", "Hip-Hop", 177, 4.9),
    Song(114, "Blinding Lights", "The Weeknd", "Pop", 200, 4.9),
    Song(115, "Snooze", "SZA", "R&B", 201, 4.8),
    Song(116, "Starboy", "The Weeknd", "Pop", 230, 4.7),
    Song(117, "Nights", "Frank Ocean", "R&B", 307, 4.9),
    Song(118, "God's Plan", "Drake", "Hip-Hop", 198, 4.6),
    Song(119, "Kill Bill", "SZA", "R&B", 153, 4.7),
    Song(120, "Money Trees", "Kendrick Lamar", "Hip-Hop", 386, 4.9),
    Song(121, "Sunflower", "Post Malone", "Pop", 158, 4.8),
    Song(122, "Creepin'", "Metro Boomin", "Hip-Hop", 221, 4.7),
    Song(123, "Pink + White", "Frank Ocean", "Soul", 184, 4.8),
    Song(124, "No Role Modelz", "J. Cole", "Hip-Hop", 292, 4.9),
    Song(125, "Save Your Tears", "The Weeknd", "Pop", 215, 4.7),
    Song(126, "Rehab", "Brent Faiyaz", "R&B", 180, 4.6),
]