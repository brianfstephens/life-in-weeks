# Setting up your calendar

The page reads a normal calendar file. All you need is a calendar and a handful of hashtags.

## Make a calendar just for this

Create a separate calendar called something like "Life in Weeks". Keeping it apart from your everyday calendar means:

- the export has only what you want in it, with no work meetings or invitations
- you can add events long after the fact without cluttering your day-to-day view

## Add events

Use **all-day events**. Put a hashtag in the title or the description (the description is tidier).

| Kind of thing | Tag | How to enter it |
|---|---|---|
| A gig or festival | `#concert` | The day it happened. The title is the band. Put the setlist and links in the description. |
| A trip | `#trip` | Start on the day you left and end on the day you got back. |
| A place you lived | `#address` | Start on the move-in date. The end date is the day you left, and the page shows "stayed 3 years". |
| School, study or a job | `#primary_school`, `#high_school`, `#university`, `#work` | Start on the first day and end on the last. |
| A wedding, birth or milestone | `#wedding`, `#birth`, `#milestone` | The day itself. |
| Anything else | `#event` | The day it happened. |
| Something to leave out | `#private` | Never appears in the page or in exports. |

A couple of habits help:

- **Keep wedding days separate from the trip.** A trip to a wedding is a `#trip`, and the wedding is its own `#wedding` event. Each becomes its own marker.
- **Keep the gig separate from the travel.** The same goes for a trip to a concert.
- **Name moves by the place**, such as "Tui Terrace Flat". The page adds "Moved to" itself.
- **Leave a note when you're unsure**, for example "date to confirm".

## What goes in a description

```
#concert
Playlist: https://open.spotify.com/playlist/xxxxxxxxxxxx
Photos: https://photos.app.goo.gl/xxxxxxxx

Support: The Kettle Drums (setlist to be determined)

The Paper Lanterns
1. Midnight Ferry
2. Paper Skies
Encore:
3. Last Train Home

Source: https://www.setlist.fm/...
```

See the main [README](../README.md#setlists-playlists-and-photos-in-a-description) for what each line does.

## Exporting the file

Menu names change from time to time, so look for "export" if these are out of date.

- **Google Calendar (computer):** **Settings**, then **Import & export**, then **Export**. This downloads a zip with one `.ics` file for each of your calendars. Unzip it and use the file for your Life in Weeks calendar. You can also open the calendar's own **Secret address in iCal format** (in that calendar's settings) in your browser to download its `.ics` file. Treat that address like a password, because anyone who has it can read the whole calendar.
- **Apple Calendar (Mac):** select the calendar, then **File, Export, Export...** and save the `.ics` file.
- **Outlook:** **File, Save Calendar** (or the equivalent export option) and choose the iCalendar format.

Then, in the page, open **Use your own calendar**, load the file and enter your birth date.

## When the result looks wrong

- **Nothing is lit.** Check the events have a hashtag. An untagged event shows as an "Other event".
- **The counts are off.** The status line says how many events were loaded. Compare it with your calendar.
- **A description looks messy.** Google Calendar sometimes saves edited descriptions as HTML. The page converts that back to plain text, including Google's redirect links.
- **An event is missing.** Recurring events are not expanded, and cancelled events are skipped.
- **A date is a day out.** Timed events use your browser's time zone. All-day events don't have this problem.
