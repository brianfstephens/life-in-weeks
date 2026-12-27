# Data format

A shareable page keeps its data in one block near the end of the file:

```html
<script type="application/json" id="snapshot">{ ... }</script>
```

You can edit that JSON by hand. Use `<` as `\u003c` inside strings so a stray `</script>` can't end the block early. The build script does this for you.

## Top level

| Field | Type | Meaning |
|---|---|---|
| `title` | text | Shown as the page heading and tab title. |
| `birth` | `"YYYY-MM-DD"` or `null` | Start of the grid. With a date, the grid has 80 rows starting that year and shows ages. With `null`, the grid starts at the first event's year and shows no ages. |
| `show` | list of categories | Which categories are switched on when the page opens. Leave out `show` to switch them all on. |
| `events` | list | The events (below). |

## Events

| Field | Type | Meaning |
|---|---|---|
| `t` | text | Title. |
| `s` | `"YYYY-MM-DD"` | First day. |
| `e` | `"YYYY-MM-DD"` | Last day, inclusive. Use the same date as `s` for a single day. |
| `l` | text | Location (optional). Shown as a map link. |
| `d` | text | Description (optional). Lines starting `Playlist:` or `Photos:` become buttons. |
| `c` | category | One of `concert`, `trip`, `life`, `other`, `stage`, `address`. |
| `col` | `"#rrggbb"` | Colour (optional). Anything without one gets an automatic colour. |

## Categories

| `c` | Drawn as | Where |
|---|---|---|
| `concert` | Lit square | Every week the event touches |
| `trip` | Circle | Every week the event touches |
| `life` | Diamond | Every week the event touches |
| `other` | Square | Every week the event touches. An event of 45 days or more is drawn as a phase. |
| `stage` | Arrow, then small square | The week it starts and the week it ends |
| `address` | House | The move-in week only. `e` is used for "stayed until" |

## Example

```json
{
  "title": "Life in weeks",
  "birth": "1990-03-15",
  "show": ["concert", "trip", "life"],
  "events": [
    { "t": "Born", "s": "1990-03-15", "e": "1990-03-15", "l": "Hamilton, New Zealand", "d": "", "c": "life", "col": "#ec4899" },
    { "t": "The Paper Lanterns", "s": "2011-05-21", "e": "2011-05-21", "l": "Town Hall, Dunedin",
      "d": "The Paper Lanterns\n1. Midnight Ferry\n2. Paper Skies", "c": "concert" }
  ]
}
```

## The sample files

`sample/sample-data.json` has the same shape plus a `tag` on each event (for example `"#concert"`). The build script uses `tag` to write `sample/sample-calendar.ics` and leaves it out of the page.
