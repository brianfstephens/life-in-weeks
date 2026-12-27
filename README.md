# Life in Weeks

**Your whole life as a grid of weeks, built from a calendar you already keep.**

*Inspired by Tim Urban's [Your Life in Weeks](https://waitbutwhy.com/2014/05/life-weeks.html) on Wait But Why.*

Every square is one week. Fill your calendar with gigs, trips, weddings, births, houses you've lived in and the schools and jobs that shaped you, and this page turns it into a personal visual history. Click any week to see what happened, with setlists, maps, Spotify playlists and photo albums a click away.

It's a single HTML file. There's no server, no account and no build step, and your data never leaves your browser unless you choose to share it.

![Life in Weeks overview with a gig's setlist open](docs/screenshots/overview.png)

> **The data in this repository is entirely fictional.** The person, the bands, the songs and the trips are invented. The two Spotify playlists are public Spotify playlists used as stand-ins, and the photo-album link is a placeholder.

## Inspiration

The idea of seeing a life as a grid of weeks comes from Tim Urban's 2014 essay [**Your Life in Weeks**](https://waitbutwhy.com/2014/05/life-weeks.html) on [Wait But Why](https://waitbutwhy.com). It's a poster of 80 rows of 52 squares, one square for every week of a long life, and it shows how finite and how full a life is. It stuck with a lot of people, and it's worth reading before anything else here.

Tim's version is a drawing you colour in by hand. This project is an attempt to **digitise that idea using data and tools most of us already have**: a calendar to hold the memories, a streaming service for the music, a photo album for the pictures. Instead of filling squares in later, you keep adding events as they happen (or remember them), and the grid fills itself.

This is an independent project and isn't affiliated with or endorsed by Wait But Why. The grid concept is theirs. Please go and read the original.

## Try it

Open `index.html` in any browser, or visit the live demo once you've turned on GitHub Pages:

`https://YOUR-USERNAME.github.io/life-in-weeks/`

Then press **Use your own calendar** and load `sample/sample-calendar.ics` to see how a calendar file becomes the page.

## What you get

| View | What it shows |
|---|---|
| **Life in weeks** | 80 rows of 52 weeks, like Wait But Why's classic poster. Every event that touches a week lights it up. |
| **Zoom in** | One to five years at a time, 13 weeks per row, with the week's start date and event names in each square. |
| **Event list** | A plain, searchable list of everything, newest first. This is the default on phones. |

- **Different shapes for different things:** a lit square is a gig, a circle is a trip, a house is a move, a diamond is a life event, an arrow marks the start of school or a job and a small square marks its end.
- **A detail panel** with the date, a map link for the venue, the full setlist in typewriter text, an **Open playlist in Spotify** button and a **Play it here** player, plus a **Photo album** button.
- **Earlier and Later buttons** that step through your life one event at a time.
- **Category filters and search** across titles, songs and places. Matching weeks stay lit.
- **Several things in one week** all show. Two gigs in the same week sit side by side.
- **Make your own** from an exported calendar file, then **download it as a shareable page**.

![Zoomed view of one year](docs/screenshots/zoom.png)

## Use it with your own calendar

1. **Keep a calendar for your life.** A separate Google (or Apple, or Outlook) calendar works best. Put one hashtag in each event's title or description (see the table below).
2. **Export it as an `.ics` file.** See [docs/CALENDAR_SETUP.md](docs/CALENDAR_SETUP.md) for the steps.
3. **Open the page, then "Use your own calendar".** Load your file and enter your birth date. Nothing is uploaded anywhere.
4. **Share it, if you want.** Press **Download as a shareable page**. That gives you one self-contained HTML file with your data inside. Post it anywhere that hosts web pages.

### Hashtags

| Tag | Appears as | Use it for |
|---|---|---|
| `#concert` (or `#gig`) | Lit square | Concerts, festivals, shows |
| `#trip` (or `#holiday`, `#travel`) | Circles across the weeks away | Holidays, work trips, road trips |
| `#address` (or `#home`) | House on the move-in week | Each place you've lived |
| `#primary_school`, `#high_school`, `#university`, `#work` | Arrow at the start, small square at the end | Schools, study and jobs |
| `#birth`, `#wedding`, `#milestone`, `#family` | Diamond | Births, weddings, graduations, anything big |
| `#event` | Event | One-off things that don't fit elsewhere |
| `#private` | Never shown | Anything you want left out of exports |

An event with no tag shows as an "Other event". If it lasts 45 days or more, the page treats it as a phase and marks its start and end.

### Setlists, playlists and photos in a description

Anything you write in the event description appears in the panel. A few lines get special treatment:

```
#concert
Playlist: https://open.spotify.com/playlist/xxxxxxxxxxxx
Photos: https://photos.app.goo.gl/xxxxxxxx

The Paper Lanterns
1. Midnight Ferry
2. Paper Skies
Encore:
3. Last Train Home
```

- The `Playlist:` line becomes the green Spotify button and the "Play it here" player.
- The `Photos:` line becomes a "Photo album" button.
- Numbered lines are laid out as a setlist, and a line followed by a numbered line becomes an artist heading.
- Any other web address becomes a clickable link.
- Lines that begin with `Order`, `Confirmation` or `Booking ref` are hidden automatically, and so is everything after a line that starts `Booking notes`.

## Shared memories: invite the people who were there

Many of the best events in a life aren't only yours: the gig you went to with friends, a wedding, a family reunion, a trip. A calendar already knows how to share an event, so you can use it to share the memory.

1. **Create the event in your Life in Weeks calendar** with its tag, setlist, playlist and photo links (see above).
2. **Invite the people who were there**, even years afterwards. Each person who accepts gets the event, with its description, in their own calendar.
3. **They keep it in their own Life in Weeks calendar.** Most calendar apps let a guest move an accepted event into a calendar of their choice.
4. **Everyone exports their own file** and loads it into this page. Their grid is pre-filled with the events you shared, and each one carries the same setlist, the same Spotify playlist and the same photo album.

The result is a small, shared memory store with no new accounts and no social network. Everyone owns their own copy, and the data lives in calendars people already have. (It isn't completely off the grid, because the photos and playlists live on whichever services you link to.)

A few things work well:

- **One shared photo album and one playlist per event.** Everyone who was there can add their pictures to the same album and see the same ones.
- **One person looks after the master event.** When they update the description, guests' copies normally update too.
- **Weddings, births, gigs and trips all work.** Anything with a date and people attached.

And a few things deserve care:

- **Guests can read everything in the description,** so keep private notes somewhere else.
- **Invitations can send emails or notifications.** A message about why you're sending a pile of old events makes it a nicer surprise. Check how your calendar app handles invitations before you invite a lot of people.
- **Ask people first.** Not everyone wants their name attached to a shared album or a public page.
- **The page never reads attendee names or email addresses** from a calendar file. It only uses each event's title, dates, location and description.

There's a fuller walkthrough in [docs/SHARED_MEMORIES.md](docs/SHARED_MEMORIES.md).

## Sharing and privacy

- A shared page contains **all the data you put in it**, readable by anyone who views the page source. The category chips only hide things from view.
- When you download a shareable page, you choose which categories go into the file. Street addresses and your birth date are **off by default**.
- Events tagged `#private` are never included.
- Please read your descriptions before posting a page publicly.
- Playlists must be **public** on Spotify for other people to open them.

## Put it on the web

You can host the page for free on GitHub Pages without using the command line. See [docs/HOSTING.md](docs/HOSTING.md) for the steps, and for how to upload a new version whenever your calendar changes.

## Project layout

```
index.html                  the whole app, with the sample data embedded
sample/sample-data.json     the fictional dataset (the source of truth)
sample/sample-calendar.ics  the same data as a calendar file with hashtags
tools/build_sample.py       rebuilds the two files above from the JSON
docs/                       calendar setup, hosting and data format guides
```

## How it works

Everything is in `index.html`: the styles, the script and a `<script type="application/json" id="snapshot">` block that holds the data. There are no dependencies. When you load an `.ics` file, the page reads it in your browser, sorts each event into a category from its hashtag, places it in an ISO week and draws the grid. The file format is described in [docs/DATA_FORMAT.md](docs/DATA_FORMAT.md).

To regenerate the sample after editing `sample/sample-data.json`:

```
python3 tools/build_sample.py
```

## Known limits

- Recurring events are not expanded. Only the first occurrence is read.
- Timed events are placed by their start date and end date in your browser's time zone.
- The grid has 52 columns, so ISO week 53 is shown in column 52.
- The Spotify player needs an internet connection and a public playlist.

## Ideas for later

- A printable poster view
- Optional hiding of event details until a visitor clicks
- Importing from other calendar sources
- Overlaying two or more people's diaries to see the memories they share
- Translations

## Contributing

Suggestions and fixes are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

[MIT](LICENSE). Use it, change it and share it. The sample data is fictional and free to reuse. The "life in weeks" concept comes from [Wait But Why](https://waitbutwhy.com/2014/05/life-weeks.html).
