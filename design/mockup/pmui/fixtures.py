"""A deterministic fake music library.

Sized and shaped like a real one: unicode, long titles, missing metadata,
compilations, single-track albums -- the cases that break a layout.
"""
from dataclasses import dataclass, field


@dataclass
class Track:
    n: int
    title: str
    secs: int


@dataclass
class Album:
    title: str
    artist: str
    year: int
    tracks: list[Track] = field(default_factory=list)
    has_art: bool = True

    @property
    def seed(self):
        return f"{self.artist}/{self.title}"

    @property
    def secs(self):
        return sum(t.secs for t in self.tracks)


def _album(artist, title, year, spec, art=True):
    return Album(title, artist, year,
                 [Track(i + 1, t, s) for i, (t, s) in enumerate(spec)],
                 has_art=art)


ALBUMS = [
    _album("Kavinsky", "OutRun", 2013, [
        ("Prelude", 78), ("Blizzard", 264), ("Odd Look", 235),
        ("Rampage", 222), ("Suburbia", 198), ("Protovision", 241),
        ("Nightcall", 258), ("Testarossa Autodrive", 191), ("Grand Canyon", 214),
    ]),
    _album("Boards of Canada", "Music Has the Right to Children", 1998, [
        ("Wildlife Analysis", 78), ("An Eagle in Your Mind", 386),
        ("The Color of the Fire", 111), ("Telephasic Workshop", 386),
        ("Triangles & Rhombuses", 111), ("Sixtyten", 349),
        ("Turquoise Hexagon Sun", 302), ("Kaini Industries", 65),
        ("Bocuma", 96), ("Roygbiv", 151), ("Rue the Whirl", 401),
    ]),
    _album("Air", "Moon Safari", 1998, [
        ("La Femme d'Argent", 429), ("Sexy Boy", 297), ("All I Need", 268),
        ("Kelly Watch the Stars", 225), ("Talisman", 256),
        ("Remember", 154), ("You Make It Easy", 240),
        ("Ce Matin-Là", 218), ("New Star in the Sky", 340),
        ("Le Voyage de Pénélope", 190),
    ]),
    _album("Portishead", "Dummy", 1994, [
        ("Mysterons", 305), ("Sour Times", 254), ("Strangers", 238),
        ("It Could Be Sweet", 256), ("Wandering Star", 232),
        ("It's a Fire", 224), ("Numb", 234), ("Roads", 302),
        ("Pedestal", 219), ("Biscuit", 302), ("Glory Box", 305),
    ]),
    _album("Bonobo", "Black Sands", 2010, [
        ("Prelude", 68), ("Kiara", 296), ("Kong", 268), ("Eyesdown", 291),
        ("El Toro", 208), ("We Could Forever", 316), ("1009", 158),
        ("All in Forms", 293), ("The Keeper", 268), ("Stay the Same", 322),
        ("Animals", 232), ("Black Sands", 292),
    ]),
    _album("Zero 7", "Simple Things", 2001, [
        ("I Have Seen", 344), ("Polaris", 331), ("Destiny", 306),
        ("Give It Away", 293), ("Simple Things", 288), ("Red Dust", 331),
        ("Distractions", 388), ("In the Waiting Line", 274),
    ]),
    _album("Tycho", "Dive", 2011, [
        ("A Walk", 320), ("Hours", 297), ("Daydream", 342),
        ("Dive", 391), ("Ascension", 285), ("Melanine", 331),
        ("Coastal Brake", 341), ("Adrift", 402),
    ]),
    _album("Röyksopp", "Melody A.M.", 2001, [
        ("So Easy", 208), ("Eple", 208), ("Sparks", 393),
        ("In Space", 262), ("Poor Leno", 234), ("A Higher Place", 285),
        ("Röyksopp's Night Out", 322), ("Remind Me", 219),
    ]),
    _album("Massive Attack", "Mezzanine", 1998, [
        ("Angel", 380), ("Risingson", 298), ("Teardrop", 331),
        ("Inertia Creeps", 356), ("Exchange", 250), ("Dissolved Girl", 366),
        ("Man Next Door", 356), ("Black Milk", 379), ("Mezzanine", 349),
    ]),
    # edge cases the layout has to survive
    _album("The Avalanches", "Since I Left You (Deluxe Remastered Anniversary Edition)",
           2000, [("Since I Left You", 279), ("Stay Another Season", 104),
                  ("Radio", 132), ("Two Hearts in 3/4 Time", 209)], art=False),
    _album("Unknown Artist", "Unknown Album", 0, [("Track 01", 187)], art=False),
    _album("坂本龍一", "async", 2017, [
        ("andata", 424), ("disintegration", 265), ("solari", 275),
        ("ZURE", 253), ("walker", 200), ("stakra", 258),
    ]),
]

PLAYLISTS = [
    ("Late Drive", 34, 8112),
    ("Sunday Morning", 21, 5340),
    ("Focus", 58, 14220),
    ("2005 Nostalgia", 42, 9960),
]


def artists():
    seen = {}
    for a in ALBUMS:
        seen.setdefault(a.artist, []).append(a)
    return sorted(seen.items(), key=lambda kv: kv[0].lower())


def by_title(title):
    return next(a for a in ALBUMS if a.title.startswith(title))


def mmss(secs):
    return f"{secs // 60}:{secs % 60:02d}"


def duration_long(secs):
    h, m = secs // 3600, (secs % 3600) // 60
    return f"{h} hr {m} min" if h else f"{m} min"


# ------------------------------------------------------------- flat views ---
def all_tracks():
    """Every track with its album, sorted by title -- the Songs list."""
    rows = [(t, a) for a in ALBUMS for t in a.tracks]
    return sorted(rows, key=lambda r: r[0].title.lower())


def bucket(title):
    """The jump-to-letter bucket a title falls in. Digits and symbols share #."""
    ch = title[:1].upper()
    return ch if "A" <= ch <= "Z" else "#"


ALPHABET = ["#"] + [chr(c) for c in range(ord("A"), ord("Z") + 1)]


def search_corpus():
    """Everything search matches against, as (kind, text, subtitle)."""
    out = []
    for name, albs in artists():
        out.append(("artist", name, f"{len(albs)} album{'s' if len(albs) > 1 else ''}"))
    for a in ALBUMS:
        out.append(("album", a.title, a.artist))
        for t in a.tracks:
            out.append(("song", t.title, a.artist))
    return out


def search(query):
    """Substring match, case-insensitive, grouped by kind."""
    q = query.strip().lower()
    if not q:
        return {}
    hits = {}
    for kind, text, sub in search_corpus():
        if q in text.lower():
            hits.setdefault(kind, []).append((text, sub))
    return hits


def next_letters(query):
    """Letters that could extend `query` and still match something.

    This is what lets the keyboard dim impossible keys: the library is known, so
    most of the alphabet is a dead end after two characters.
    """
    q = query.strip().lower()
    nxt = set()
    for _, text, _ in search_corpus():
        low = text.lower()
        start = 0
        while True:
            i = low.find(q, start)
            if i == -1:
                break
            if i + len(q) < len(low):
                nxt.add(low[i + len(q)].upper())
            start = i + 1
    return nxt


SETTINGS = [
    ("Playback", None, None),
    ("Shuffle", "Off", "Play the queue in order, or shuffled. Shuffle survives a restart."),
    ("Repeat", "All", "Off, one track, or the whole queue."),
    ("Gapless", "On", "Pre-roll the next track so albums mixed without gaps play unbroken. Costs a little memory."),
    ("Crossfade", "Off", "Overlap the end of one track with the start of the next."),
    ("Resume on launch", "On", "Reopen where you stopped, including position within the track."),
    ("Library", None, None),
    ("Music folder", "/roms/music", "Where the scanner looks. Anything readable on the card works."),
    ("Rescan library", "1,248 tracks", "Walk the music folder again and rebuild the index."),
    ("Display", None, None),
    ("Accent colour", "Orange", "Tints selection, progress and section labels. Six choices; nothing else changes."),
    ("Show button hints", "On", "The legend along the bottom edge."),
    ("Sleep timer", "Off", "Stop playback after a set time. The screen sleeps sooner and independently."),
    ("About", None, None),
    ("Version", "0.1.0-dev", "Build identifier, and the licences of everything bundled."),
]


# Favourites are a single toggle, not a rating. Stored as track identities.
FAVOURITES = {"Nightcall", "Roads", "Teardrop", "Kiara", "Eple",
              "Turquoise Hexagon Sun", "In the Waiting Line"}


def is_favourite(track):
    return track.title in FAVOURITES


def playlist_tracks(name="Late Drive", n=9):
    """Concrete contents for a playlist, drawn deterministically from the library."""
    rows = all_tracks()
    step = max(1, len(rows) // n)
    return [rows[(i * step + 3) % len(rows)] for i in range(n)]


SORT_MODES = [("Title", True), ("Artist", False), ("Album", False),
              ("Recently added", False), ("Duration", False)]

SLEEP_OPTIONS = [("Off", True), ("15 minutes", False), ("30 minutes", False),
                 ("1 hour", False), ("End of album", False)]

# Tracks the scanner indexed but the decoder refuses. A real library has these.
UNPLAYABLE = {"Two Hearts in 3/4 Time", "Polaris"}
