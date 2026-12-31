# pages

## $: page

A page of a cockpit screen. Name it in Pages of a screen.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Area | rectangle [x, y, width, height] | NONE | [0,0,338,248] | The part of the drawing that fills the screen. All positions of the page are in these units. |
| Elements | list of Type: text, number, bar, line, box, arc, needle, list, instrument | NONE | required | What the page draws. A later element is over an earlier one. |

## $.Elements[][Type=text]: page text

A text that does not change.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element shows while this is true. If it is absent, the element always shows. |
| Color | colour #RRGGBB | NONE | "#E8ECE6" | The colour of the element. |
| Colors | list of block page colour | NONE | [] | Colours for a condition, for example a warning. The first one that applies replaces Color. |
| X | number -1000000..1000000 | NONE | required | The horizontal position. |
| Y | number -1000000..1000000 | NONE | required | The top of the text. |
| Size | number 0..4096 | NONE | 8.0 | The height of the text. The lowest text is 8. |
| Align | alignment: left, center, right | NONE | "left" | Which side of the text X is. |
| Text | string | NONE | required | The text. |

## $.Elements[][Type=text].Colors[]: page colour

A colour that an element has while a condition is true.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element has this colour while this is true. If it is absent, it is always true. |
| Above | number -1000000..1000000 | NONE | -1000000.0 | The element has this colour only while its number is more than this. |
| Below | number -1000000..1000000 | NONE | 1000000.0 | The element has this colour only while its number is less than this. |
| Color | colour #RRGGBB | NONE | required | The colour. |

## $.Elements[][Type=number]: page number

A number that changes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element shows while this is true. If it is absent, the element always shows. |
| Color | colour #RRGGBB | NONE | "#E8ECE6" | The colour of the element. |
| Colors | list of block page colour | NONE | [] | Colours for a condition, for example a warning. The first one that applies replaces Color. |
| X | number -1000000..1000000 | NONE | required | The horizontal position. |
| Y | number -1000000..1000000 | NONE | required | The top of the text. |
| Size | number 0..4096 | NONE | 8.0 | The height of the text. The lowest text is 8. |
| Align | alignment: left, center, right | NONE | "left" | Which side of the text X is. |
| Value | block page value | NONE | required | The number. |
| Decimals | integer 0..4 | NONE | 0 | The digits after the point. |
| Digits | integer 1..9 | NONE | 1 | The least number of digits before the point. 3 writes 007. |
| Wrap | number 0..1000000 | NONE | 0.0 | The number starts again at 0 when it gets to this. 360 shows a heading of 359.7 as 0. 0 has no limit. |
| Clock | boolean | NONE | false | If true, the number is a time in seconds and shows as minutes and seconds, 05:30. |
| Before | string | NONE | "" | The text before the number. |
| After | string | NONE | "" | The text after the number, for example its unit. |

## $.Elements[][Type=number].Colors[]: page colour

A colour that an element has while a condition is true.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element has this colour while this is true. If it is absent, it is always true. |
| Above | number -1000000..1000000 | NONE | -1000000.0 | The element has this colour only while its number is more than this. |
| Below | number -1000000..1000000 | NONE | 1000000.0 | The element has this colour only while its number is less than this. |
| Color | colour #RRGGBB | NONE | required | The colour. |

## $.Elements[][Type=number].Value: page value

A number that an element shows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Of | string | NONE | required | What the number is: a variable of the craft, or a reading of a page. |
| Gain | number -1000000..1000000 | NONE | 1.0 | Multiplies it. |
| Low | number -1000000..1000000 | NONE | -1000000.0 | The part before Gain is never less than this. |
| High | number -1000000..1000000 | NONE | 1000000.0 | The part before Gain is never more than this. |
| Offset | number -1000000..1000000 | NONE | 0.0 | Added to the number. |
| Plus | list of block page term | NONE | [] | More numbers that are added. |
| When | condition block | NONE | {} | While this is false, the number is Else. If it is absent, it is always true. |
| Else | number -1000000..1000000 | NONE | 0.0 | The number while When is false. |

## $.Elements[][Type=number].Value.Plus[]: page term

One more number that is added to a value.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Of | string | NONE | required | What the number is: a variable of the craft, or a reading of a page. |
| Gain | number -1000000..1000000 | NONE | 1.0 | Multiplies it. |
| Low | number -1000000..1000000 | NONE | -1000000.0 | The part before Gain is never less than this. |
| High | number -1000000..1000000 | NONE | 1000000.0 | The part before Gain is never more than this. |

## $.Elements[][Type=bar]: page bar

A bar that a value fills. For its frame, add a box.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element shows while this is true. If it is absent, the element always shows. |
| Color | colour #RRGGBB | NONE | "#E8ECE6" | The colour of the element. |
| Colors | list of block page colour | NONE | [] | Colours for a condition, for example a warning. The first one that applies replaces Color. |
| X | number -1000000..1000000 | NONE | required | The left edge. |
| Y | number -1000000..1000000 | NONE | required | The top edge. |
| Width | number 0..4096 | NONE | required | The width of the full bar. |
| Height | number 0..4096 | NONE | required | The height of the full bar. |
| Value | block page value | NONE | required | The value that fills the bar. |
| Min | number -1000000..1000000 | NONE | 0.0 | The value of an empty bar. |
| Max | number -1000000..1000000 | NONE | 100.0 | The value of a full bar. |
| Grow | direction: up, down, right, left | NONE | "up" | The way in which the bar grows. |

## $.Elements[][Type=bar].Colors[]: page colour

A colour that an element has while a condition is true.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element has this colour while this is true. If it is absent, it is always true. |
| Above | number -1000000..1000000 | NONE | -1000000.0 | The element has this colour only while its number is more than this. |
| Below | number -1000000..1000000 | NONE | 1000000.0 | The element has this colour only while its number is less than this. |
| Color | colour #RRGGBB | NONE | required | The colour. |

## $.Elements[][Type=bar].Value: page value

A number that an element shows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Of | string | NONE | required | What the number is: a variable of the craft, or a reading of a page. |
| Gain | number -1000000..1000000 | NONE | 1.0 | Multiplies it. |
| Low | number -1000000..1000000 | NONE | -1000000.0 | The part before Gain is never less than this. |
| High | number -1000000..1000000 | NONE | 1000000.0 | The part before Gain is never more than this. |
| Offset | number -1000000..1000000 | NONE | 0.0 | Added to the number. |
| Plus | list of block page term | NONE | [] | More numbers that are added. |
| When | condition block | NONE | {} | While this is false, the number is Else. If it is absent, it is always true. |
| Else | number -1000000..1000000 | NONE | 0.0 | The number while When is false. |

## $.Elements[][Type=bar].Value.Plus[]: page term

One more number that is added to a value.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Of | string | NONE | required | What the number is: a variable of the craft, or a reading of a page. |
| Gain | number -1000000..1000000 | NONE | 1.0 | Multiplies it. |
| Low | number -1000000..1000000 | NONE | -1000000.0 | The part before Gain is never less than this. |
| High | number -1000000..1000000 | NONE | 1000000.0 | The part before Gain is never more than this. |

## $.Elements[][Type=line]: page line

A line through some points.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element shows while this is true. If it is absent, the element always shows. |
| Color | colour #RRGGBB | NONE | "#E8ECE6" | The colour of the element. |
| Colors | list of block page colour | NONE | [] | Colours for a condition, for example a warning. The first one that applies replaces Color. |
| Points | list of number -1000000..1000000 | NONE | required | The points: [x, y, x, y, ...]. One point is a dot. |
| Thickness | number 0..4096 | NONE | 1.1 | The thickness of the line. The thinnest line is 1.5. |

## $.Elements[][Type=line].Colors[]: page colour

A colour that an element has while a condition is true.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element has this colour while this is true. If it is absent, it is always true. |
| Above | number -1000000..1000000 | NONE | -1000000.0 | The element has this colour only while its number is more than this. |
| Below | number -1000000..1000000 | NONE | 1000000.0 | The element has this colour only while its number is less than this. |
| Color | colour #RRGGBB | NONE | required | The colour. |

## $.Elements[][Type=box]: page box

A frame or a filled area.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element shows while this is true. If it is absent, the element always shows. |
| Color | colour #RRGGBB | NONE | "#E8ECE6" | The colour of the element. |
| Colors | list of block page colour | NONE | [] | Colours for a condition, for example a warning. The first one that applies replaces Color. |
| X | number -1000000..1000000 | NONE | required | The left edge. |
| Y | number -1000000..1000000 | NONE | required | The top edge. |
| Width | number 0..4096 | NONE | required | The width. |
| Height | number 0..4096 | NONE | required | The height. |
| Thickness | number 0..4096 | NONE | 1.1 | The thickness of the line. The thinnest line is 1.5. |
| Cut | number 0..4096 | NONE | 0.0 | How much of each corner of the frame is cut off. |
| Filled | boolean | NONE | false | If true, the box is a full area and not a frame. |

## $.Elements[][Type=box].Colors[]: page colour

A colour that an element has while a condition is true.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element has this colour while this is true. If it is absent, it is always true. |
| Above | number -1000000..1000000 | NONE | -1000000.0 | The element has this colour only while its number is more than this. |
| Below | number -1000000..1000000 | NONE | 1000000.0 | The element has this colour only while its number is less than this. |
| Color | colour #RRGGBB | NONE | required | The colour. |

## $.Elements[][Type=arc]: page arc

A circle or a part of it. 0 degrees is up, and the angle goes clockwise.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element shows while this is true. If it is absent, the element always shows. |
| Color | colour #RRGGBB | NONE | "#E8ECE6" | The colour of the element. |
| Colors | list of block page colour | NONE | [] | Colours for a condition, for example a warning. The first one that applies replaces Color. |
| X | number -1000000..1000000 | NONE | required | The centre. |
| Y | number -1000000..1000000 | NONE | required | The centre. |
| Radius | number 0..4096 | NONE | required | The radius. |
| From | number -1000000..1000000 | DEGREES | 0.0 | Where the arc starts. |
| To | number -1000000..1000000 | DEGREES | 360.0 | Where the arc ends. |
| Thickness | number 0..4096 | NONE | 1.1 | The thickness of the line. The thinnest line is 1.5. |

## $.Elements[][Type=arc].Colors[]: page colour

A colour that an element has while a condition is true.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element has this colour while this is true. If it is absent, it is always true. |
| Above | number -1000000..1000000 | NONE | -1000000.0 | The element has this colour only while its number is more than this. |
| Below | number -1000000..1000000 | NONE | 1000000.0 | The element has this colour only while its number is less than this. |
| Color | colour #RRGGBB | NONE | required | The colour. |

## $.Elements[][Type=needle]: page needle

The needle of a dial. 0 degrees is up, and the angle goes clockwise.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element shows while this is true. If it is absent, the element always shows. |
| Color | colour #RRGGBB | NONE | "#E8ECE6" | The colour of the element. |
| Colors | list of block page colour | NONE | [] | Colours for a condition, for example a warning. The first one that applies replaces Color. |
| X | number -1000000..1000000 | NONE | required | The centre of the dial. |
| Y | number -1000000..1000000 | NONE | required | The centre of the dial. |
| Inner | number 0..4096 | NONE | 0.0 | Where the needle starts, from the centre. |
| Outer | number 0..4096 | NONE | required | Where the needle ends, from the centre. |
| Value | block page value | NONE | required | The value that turns the needle. |
| Min | number -1000000..1000000 | NONE | 0.0 | The value at From. |
| Max | number -1000000..1000000 | NONE | 100.0 | The value at To. |
| From | number -1000000..1000000 | DEGREES | -135.0 | The angle of the needle at Min. |
| To | number -1000000..1000000 | DEGREES | 135.0 | The angle of the needle at Max. |
| Thickness | number 0..4096 | NONE | 2.2 | The thickness of the needle. |

## $.Elements[][Type=needle].Colors[]: page colour

A colour that an element has while a condition is true.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element has this colour while this is true. If it is absent, it is always true. |
| Above | number -1000000..1000000 | NONE | -1000000.0 | The element has this colour only while its number is more than this. |
| Below | number -1000000..1000000 | NONE | 1000000.0 | The element has this colour only while its number is less than this. |
| Color | colour #RRGGBB | NONE | required | The colour. |

## $.Elements[][Type=needle].Value: page value

A number that an element shows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Of | string | NONE | required | What the number is: a variable of the craft, or a reading of a page. |
| Gain | number -1000000..1000000 | NONE | 1.0 | Multiplies it. |
| Low | number -1000000..1000000 | NONE | -1000000.0 | The part before Gain is never less than this. |
| High | number -1000000..1000000 | NONE | 1000000.0 | The part before Gain is never more than this. |
| Offset | number -1000000..1000000 | NONE | 0.0 | Added to the number. |
| Plus | list of block page term | NONE | [] | More numbers that are added. |
| When | condition block | NONE | {} | While this is false, the number is Else. If it is absent, it is always true. |
| Else | number -1000000..1000000 | NONE | 0.0 | The number while When is false. |

## $.Elements[][Type=needle].Value.Plus[]: page term

One more number that is added to a value.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Of | string | NONE | required | What the number is: a variable of the craft, or a reading of a page. |
| Gain | number -1000000..1000000 | NONE | 1.0 | Multiplies it. |
| Low | number -1000000..1000000 | NONE | -1000000.0 | The part before Gain is never less than this. |
| High | number -1000000..1000000 | NONE | 1000000.0 | The part before Gain is never more than this. |

## $.Elements[][Type=list]: page list

Lines of text, for example warnings. A line that does not show leaves no gap.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element shows while this is true. If it is absent, the element always shows. |
| Color | colour #RRGGBB | NONE | "#E8ECE6" | The colour of the element. |
| Colors | list of block page colour | NONE | [] | Colours for a condition, for example a warning. The first one that applies replaces Color. |
| X | number -1000000..1000000 | NONE | required | The left edge of the text. |
| Y | number -1000000..1000000 | NONE | required | The top of the first line. |
| Size | number 0..4096 | NONE | 8.0 | The height of the text. The lowest text is 8. |
| Step | number 0..4096 | NONE | 14.0 | The distance between two lines. |
| Rows | list of block page row | NONE | required | The lines, the first one at the top. |
| Frame | rectangle [x, y, width, height] | NONE | absent | A frame that shows while a line shows. If it is absent, there is no frame. |

## $.Elements[][Type=list].Colors[]: page colour

A colour that an element has while a condition is true.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element has this colour while this is true. If it is absent, it is always true. |
| Above | number -1000000..1000000 | NONE | -1000000.0 | The element has this colour only while its number is more than this. |
| Below | number -1000000..1000000 | NONE | 1000000.0 | The element has this colour only while its number is less than this. |
| Color | colour #RRGGBB | NONE | required | The colour. |

## $.Elements[][Type=list].Rows[]: page row

One line of a list.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Text | string | NONE | required | The text of the line. |
| When | condition block | NONE | {} | The line shows while this is true. If it is absent, the line always shows. |

## $.Elements[][Type=instrument]: page instrument

A full instrument that the engine draws. It has its own colours.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element shows while this is true. If it is absent, the element always shows. |
| Color | colour #RRGGBB | NONE | "#E8ECE6" | The colour of the element. |
| Colors | list of block page colour | NONE | [] | Colours for a condition, for example a warning. The first one that applies replaces Color. |
| Name | instrument: airspeed, attitude, altimeter, climb, compass, map, home_needle, home_mark | NONE | required | Which instrument: attitude is the horizon, climb is the vertical speed, compass turns with the heading, and map is the known ground with the range of the screen. home_needle points to home on a compass. home_mark is the line to home and its mark on a map. Home is the last place on the ground. These two do not show while it is not known. |
| X | number -1000000..1000000 | NONE | required | The centre. |
| Y | number -1000000..1000000 | NONE | required | The centre. |
| Radius | number 0..4096 | NONE | 34.0 | The radius, or half the width of the horizon. |
| Reach | number 0.01..1 | SHARE | 1.0 | For map and home_mark: the part of the range of the screen that Radius shows. |

## $.Elements[][Type=instrument].Colors[]: page colour

A colour that an element has while a condition is true.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | {} | The element has this colour while this is true. If it is absent, it is always true. |
| Above | number -1000000..1000000 | NONE | -1000000.0 | The element has this colour only while its number is more than this. |
| Below | number -1000000..1000000 | NONE | 1000000.0 | The element has this colour only while its number is less than this. |
| Color | colour #RRGGBB | NONE | required | The colour. |
