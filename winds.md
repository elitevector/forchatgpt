# winds

## $: wind

One kind of wind. The game selects a wind, and after some minutes it selects the next one.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| General | block wind general | NONE | required | The name of the wind. |
| Speed | [min, max], each a number 0..40 | BLOCKS_PER_SECOND | required | The speed at 10 blocks above the ground. The game takes a value between the two numbers. |
| Swell | number 0..1 | SHARE | 0.2 | How much the speed slowly goes up and down, as a share of the speed. |
| SwellPeriod | number 5..3600 | SECONDS | 90.0 | The time of one slow change of the speed. |
| Turn | number 0..180 | DEGREES | 20.0 | How much the direction slowly turns to each side. |
| TurnPeriod | number 5..3600 | SECONDS | 240.0 | The time of one slow turn. |
| Gusts | block gusts | NONE | {} | The gusts. |
| Growth | number 0..0.5 | NONE | 0.14 | How the speed grows with the height: speed * (height / 10)^Growth. 0 is the same speed at each height. |
| SlopeScale | number 0..2 | NONE | 1.0 | How much the air goes up in front of a hill and down behind it. 1 is the real value. 0 is off. |
| Thermals | block thermals | NONE | absent | Columns of warm air. If it is absent, there are none. |
| Duration | [min, max], each a number 10..86400 | SECONDS | [300.0,900.0] | How long the wind blows. The game takes a value between the two numbers. |
| Blend | number 1..600, rounded to a tick (1/20) | SECONDS | 30.0 | The length of the change from the wind before to this wind. |
| Weight | number 0..1000 | NONE | 10.0 | How frequently the game selects this wind, compared with the other winds. 0 is only for a command or an add-on. |
| When | condition block | NONE | {} | The sky that this wind needs. The facts are rain and thunder (0 to 1), hour (0 to 24, 0 is midnight) and dimension (an id). If it is absent, the wind can blow at each time. |

## $.General: wind general

The name of the wind.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Name | text string or language map | NONE | required | The name that a player sees. |

## $.Gusts: gusts

Short, strong parts of the wind. They move with the air.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Strength | number 0..1 | SHARE | 0.3 | How strong the gusts are, as a share of the speed. 0 is a smooth wind. |
| Length | number 5..1000 | BLOCKS | 60.0 | The size of a gust. A short gust shakes a craft. A long gust carries it. |
| Rise | number 0..1 | SHARE | 0.4 | How much the gusts go up and down, as a share of their strength. |

## $.Thermals: thermals

Columns of warm air that goes up. Between them the air sinks slowly.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Speed | number 0..15 | BLOCKS_PER_SECOND | 2.5 | How fast the air goes up in the middle of a strong column. |
| Radius | number 5..500 | BLOCKS | 40.0 | The radius of a column. |
| Spacing | number 15..5000 | BLOCKS | 250.0 | The distance between two columns. It is not less than three times Radius. |
| Top | number 20..1000 | BLOCKS | 180.0 | The height above the ground at which a column ends. |
