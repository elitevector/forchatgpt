# cards

## $: cards file

The cards, in the order of the file.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Cards | list of block hint | NONE | required | The hints. A later file with the same id replaces a hint. |

## $.Cards[]: hint

One card: what it shows, when, where and for how long.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | id namespace:path | NONE | required | The id of the hint. A later file with the same id replaces the hint. |
| Kind | card kind: prompt, list, controls, ammo, notice, refusal, tip, tooltip, panel | NONE | required | The type of the hint. It sets the defaults of Once and Anchor. |
| On | event id | NONE | absent | The event that shows the card. Write only one of On, When and While, but On can also have a When. |
| When | condition block | NONE | absent | The card shows when this condition becomes true. With On, the condition must be true at the time of the event. |
| While | condition block | NONE | absent | The card shows while this condition is true. |
| Once | once rule: player, session, always | NONE | absent | How often the card shows: player is one time only, session is one time in each session. If it is absent, a tip uses player and other types use always. |
| Priority | integer | NONE | 0 | If two cards have the same place, the card with the higher number shows. |
| Anchor | "Crosshair" or an anchor block | NONE | absent | The place of the card. If it is absent, the place of its type applies. |
| Card | block card | NONE | required | What the card shows. |
| Hold | integer 0..2147483647 | NONE | absent | How long a card with When or On shows, in milliseconds. If it is absent, the time of its type applies. |
| Tour | string | NONE | absent | The id of a tour, which is a sequence of tips. Only step 1 has an event or a condition. |
| Step | integer | NONE | 0 | The number of the tip in its tour. The first tip is 1. |
| Light | "Crosshair" or an anchor block | NONE | absent | Only for a tip: the place that has the light. If it is absent, Anchor applies. |
| Side | tip side: beside, above | NONE | absent | Only for a tip: the side of the lit place that the tip uses first. |
| Done | condition block | NONE | absent | Only for a tip: the condition that is true when the player did what the tip says. Then the tip ends and does not show again. If it is absent, only a click ends the tip. |

## $.Cards[].Anchor: anchor

The point to which a card belongs. Write only one of these keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Home | string | NONE | absent | A fixed place on the screen: controls, ammo, notice, centre, map.lists, map.coords, map.side, map.camera, notice.top, notice.corner, craft, seats. |
| Card | string | NONE | absent | The card of the hint with this id. |
| Widget | string | NONE | absent | A part of a screen, by its id. |
| From | string | NONE | absent | A place that the game finds while it runs, for example hover.slot. If there is no such place, the card does not show. |
| Point | [x, y] of whole numbers | PIXELS | absent | A point on the screen: x, y. |
| Slot | [x, y] of whole numbers | PIXELS | absent | The upper left corner of an inventory slot: x, y. |

## $.Cards[].Card: card

What a card shows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Header | text: lang key, =literal, {name} or {Key, Args} | NONE | absent | The grey text at the top: what the card is. |
| HeaderRight | text: lang key, =literal, {name} or {Key, Args} | NONE | absent | The grey text at the top on the right. |
| Title | text: lang key, =literal, {name} or {Key, Args} | NONE | absent | The title: what the player looks at. |
| Body | text: lang key, =literal, {name} or {Key, Args} | NONE | absent | The body text. [X] in the text shows the key X. |
| Rows | list of rows or {From} | NONE | [] | The rows of the card. {From: id} takes the rows that the game makes. |
| Columns | whole number or {Full, Compact, Hint} | NONE | 1 | The number of columns for each level of Card detail. |
| Selected | integer 0..2147483647 | NONE | absent | The number of the selected row. The first row is 0. |
| SelectKey | key plate: key.<name>, @L, @R, @W, =label or + | NONE | absent | The key that shows on the selected row. A row of a source shows its own key. |
| Foot | list of block foot pair | NONE | [] | Keys and what they do, on the lowest line of the card. |
| MinWidth | integer 0..2147483647 | PIXELS | 0 | The smallest width of the card. |
| BodyW | whole number or {Full, Compact, Hint} | PIXELS | 0 | The width of the body text for each level of Card detail. 0 uses the standard width. |
| Progress | block progress | NONE | absent | A line with the time and a strip below the title. |

## $.Cards[].Card.Header: text

A text with values in it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Key | string | NONE | required | The translation key. |
| Args | list of string | NONE | [] | The values, in order: {name} is a value from the game, =text is the text itself, and all other values are translation keys. |

## $.Cards[].Card.HeaderRight: text

A text with values in it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Key | string | NONE | required | The translation key. |
| Args | list of string | NONE | [] | The values, in order: {name} is a value from the game, =text is the text itself, and all other values are translation keys. |

## $.Cards[].Card.Title: text

A text with values in it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Key | string | NONE | required | The translation key. |
| Args | list of string | NONE | [] | The values, in order: {name} is a value from the game, =text is the text itself, and all other values are translation keys. |

## $.Cards[].Card.Body: text

A text with values in it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Key | string | NONE | required | The translation key. |
| Args | list of string | NONE | [] | The values, in order: {name} is a value from the game, =text is the text itself, and all other values are translation keys. |

## $.Cards[].Card.Rows[]: row

One line of a card.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Keys | list of key plate: key.<name>, @L, @R, @W, =label or + | NONE | [] | The keys before the text. |
| Text | text: lang key, =literal, {name} or {Key, Args} | NONE | required | The text of the row. |
| Kind | row kind: act, info, off | NONE | "act" | act: a usual row with keys. info: a grey row that a player cannot select. off: a pale row that does not operate. |
| Value | text: lang key, =literal, {name} or {Key, Args} | NONE | absent | The grey text on the right. |
| When | condition block | NONE | absent | The row shows only while this condition is true. |
| OffWhen | condition block | NONE | absent | The row is off while this condition is true. |

## $.Cards[].Card.Rows[].Text: text

A text with values in it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Key | string | NONE | required | The translation key. |
| Args | list of string | NONE | [] | The values, in order: {name} is a value from the game, =text is the text itself, and all other values are translation keys. |

## $.Cards[].Card.Rows[].Value: text

A text with values in it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Key | string | NONE | required | The translation key. |
| Args | list of string | NONE | [] | The values, in order: {name} is a value from the game, =text is the text itself, and all other values are translation keys. |

## $.Cards[].Card.Rows: rows source

Rows that the game makes. If it makes none, the card does not show.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | string | NONE | required | The id of the source of the rows. |

## $.Cards[].Card.Columns: columns

The number of columns for each level of Card detail.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Full | integer | NONE | required | The columns at full detail. |
| Compact | integer | NONE | absent | The columns at compact detail. If it is absent, Full applies. |
| Hint | integer | NONE | absent | The columns at hint detail. If it is absent, Full applies. |

## $.Cards[].Card.Foot[]: foot pair

Keys and what they do, on the lowest line of the card.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Keys | list of key plate: key.<name>, @L, @R, @W, =label or + | NONE | required | The keys. |
| Verb | text: lang key, =literal, {name} or {Key, Args} | NONE | required | What the keys do. |

## $.Cards[].Card.Foot[].Verb: text

A text with values in it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Key | string | NONE | required | The translation key. |
| Args | list of string | NONE | [] | The values, in order: {name} is a value from the game, =text is the text itself, and all other values are translation keys. |

## $.Cards[].Card.BodyW: widths

The width of the body text for each level of Card detail.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Full | integer | PIXELS | required | The width at full detail. |
| Compact | integer | PIXELS | absent | The width at compact detail. If it is absent, Full applies. |
| Hint | integer | PIXELS | absent | The width at hint detail. If it is absent, Compact applies. |

## $.Cards[].Card.Progress: progress

A line with the time and a strip below the title, for example for a track of the radio.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Fraction | string | NONE | required | The name of the value that fills the strip, from 0 to 1. |
| Text | text: lang key, =literal, {name} or {Key, Args} | NONE | required | The text of the line with the time. |
| Mode | string | NONE | required | The name of the value that gives the state: play, seek or load. |

## $.Cards[].Card.Progress.Text: text

A text with values in it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Key | string | NONE | required | The translation key. |
| Args | list of string | NONE | [] | The values, in order: {name} is a value from the game, =text is the text itself, and all other values are translation keys. |

## $.Cards[].Light: anchor

The point to which a card belongs. Write only one of these keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Home | string | NONE | absent | A fixed place on the screen: controls, ammo, notice, centre, map.lists, map.coords, map.side, map.camera, notice.top, notice.corner, craft, seats. |
| Card | string | NONE | absent | The card of the hint with this id. |
| Widget | string | NONE | absent | A part of a screen, by its id. |
| From | string | NONE | absent | A place that the game finds while it runs, for example hover.slot. If there is no such place, the card does not show. |
| Point | [x, y] of whole numbers | PIXELS | absent | A point on the screen: x, y. |
| Slot | [x, y] of whole numbers | PIXELS | absent | The upper left corner of an inventory slot: x, y. |
