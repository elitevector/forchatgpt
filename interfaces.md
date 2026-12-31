# interfaces

## $: interface

An interface: the layers of a picture with instruments.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Layers | list of Type: airframe, anvis, boot, cells, cyclic, detector, gunner, keys, no_signal, pod, rounds, sticks, tracks, vector, or the id of an add-on | NONE | required | The layers, in draw order. Type names the module that draws the layer. A layer of an add-on has the id of the add-on there. |

## $.Layers[][Type=airframe]: airframe layer

This layer draws nothing. The craft card shows the airframe lines of the craft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=anvis]: anvis layer

The flight symbols of a rotorcraft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |
| Style | block style | NONE | {} | The units and the colours of the symbols. |

## $.Layers[][Type=anvis].Style: style

The units and the colours of the flight symbols.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Ink | colour #RRGGBB or #AARRGGBB | NONE | "#FF87FF8B" | The colour of the symbols. |
| Warn | colour #RRGGBB or #AARRGGBB | NONE | "#FFFFC66A" | The colour of a warning. |
| Shadow | colour #RRGGBB or #AARRGGBB | NONE | "#BC0A1A0C" | The colour of the shadow of the symbols. |
| PitchSpacing | number 0.1..16 | PIXELS | 2.0 | The height of one degree on the pitch ladder. |
| Speed | block style unit | NONE | {} | The unit of the speed. |
| Height | block style unit | NONE | {} | The unit of the height. |
| Climb | block style unit | NONE | {} | The unit of the climb rate: the units of Height for each Per seconds. |
| RotorLow | number 0..2 | NONE | 0.9 | The rotor speed below which the rotor line gives a warning, as a share of the full speed. |
| LowHeight | number 0..1000000 | NONE | 5.0 | A low rotor speed gives a warning only above this height, in the unit of Height. |
| ClimbRange | number 1..1000000 | NONE | 2000.0 | The largest climb rate on the scale, in the unit of Climb. |
| RadarMax | number 1..1000000 | NONE | 1000.0 | Below this height, the display shows the height as a number, in the unit of Height. |
| RadarBar | number 1..1000000 | NONE | 200.0 | The height that fills the height bar, in the unit of Height. |
| RadarBarFrom | number 1..1000000 | NONE | 250.0 | Below this height, the display shows the height bar, in the unit of Height. |

## $.Layers[][Type=anvis].Style.Speed: style unit

The unit of the speed: its label and its factor.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Label | string | NONE | "KT" | The label that is shown. |
| Per | number 1.0E-9..1000000000 | NONE | 1.943844 | The factor to this unit: from metres for a height, from metres per second for a speed. For a climb rate, it is the number of seconds. |

## $.Layers[][Type=anvis].Style.Height: style unit

The unit of the height: its label and its factor.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Label | string | NONE | "FT" | The label that is shown. |
| Per | number 1.0E-9..1000000000 | NONE | 3.28084 | The factor to this unit: from metres for a height, from metres per second for a speed. For a climb rate, it is the number of seconds. |

## $.Layers[][Type=anvis].Style.Climb: style unit

The unit of the climb: its label and its factor.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Label | string | NONE | "FPM" | The label that is shown. |
| Per | number 1.0E-9..1000000000 | NONE | 60.0 | The factor to this unit: from metres for a height, from metres per second for a speed. For a climb rate, it is the number of seconds. |

## $.Layers[][Type=boot]: boot layer

The logo, the version and the menu hint while the system starts.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=cells]: cells layer

A panel of character cells.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Elements | list of block cell | NONE | absent | The cells, in draw order. If it is absent, the standard panel applies. |
| Editable | boolean | NONE | false | If true, the panel that the player saved on the craft replaces this panel. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=cells].Elements[]: cell

One cell of a panel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Name | cell kind name | NONE | required | The kind of the cell. |
| X | number | NONE | required | The column of the grid from the left. A fraction is permitted. The cell always stays on the grid. |
| Y | number | NONE | required | The row of the grid from the top. A fraction is permitted. The cell always stays on the grid. |
| Visible | boolean | NONE | true | If false, the cell is hidden. |
| Text | string | NONE | "" | The text of the player, for a cell that can show it. If it is empty, the cell shows its usual text. |

## $.Layers[][Type=cyclic]: cyclic layer

The cyclic stick of a rotorcraft, in first person.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=detector]: detector layer

Frames around the crafts in the picture of the camera.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |
| Range | number 1..1024 | BLOCKS | 1024.0 | The largest distance at which a craft gets a frame. |
| MinSize | number 0..64 | BLOCKS | 1.8 | A craft smaller than this gets no frame. |
| AcquireTime | number 0..60 | SECONDS | 0.7 | The time a craft must be in sight before its frame appears. |
| Thickness | number 0.5..8 | NONE | 1.0 | Multiplies the thickness of the lines of a frame. |
| Corner | number 0.05..0.5 | SHARE | 0.25 | The length of a corner of the frame, as a share of the shorter side. 0.5 is a closed frame. |
| Margin | number 1..4 | NONE | 1.25 | How much larger than the craft the frame is. |
| Color | colour #RRGGBB | NONE | absent | The colour of the frames. If it is absent, the interface theme gives it. |
| Outline | colour #RRGGBB | NONE | absent | The colour of the thin edge of the lines. If it is absent, the interface theme gives it. |
| Shape | shape: square, box | NONE | "square" | The shape of a frame: square has equal sides, box is as wide and as high as the craft looks in the picture. |

## $.Layers[][Type=gunner]: gunner layer

The panel of a ground vehicle: the crosshair, the sight frame, the range and the key hints.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Reticles | map of reticle name: autocannon, cannon, flak, machine_gun, missile, seeker | NONE | {} | The reticle of each mount, by mount id. A mount that is not in the list has the reticle cannon. |
| Labels | map of string | NONE | {} | The name of each mount, by mount id. A mount that is not in the list shows the name of its round. |
| Keys | list of block key hint | NONE | [] | The key hints, in order. |
| Anchor | screen, gun | NONE | "screen" | Where the sight is drawn: screen is the screen centre, gun is the line of the gun. |
| Range | line, impact | NONE | "line" | The range that the sight shows: line is the distance along the line of the gun, impact is the distance to where the round comes down. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=gunner].Keys[]: key hint

One key hint: a key with a text, or an action of the craft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Key | string | NONE | "" | The name of a key binding (key.mcs.bind.exit) or of a key (key.keyboard.j). Required when Action is absent. |
| Text | string | NONE | "" | What the key does. If Action is set and this text is empty, the hint shows the label of the action. Required when Action is absent. |
| Action | string | NONE | "" | The id of a key action of the craft, from "Actions". The hint always shows the current key of this action. |

## $.Layers[][Type=keys]: keys layer

This layer draws nothing. The controls card at the bottom centre shows its key hints.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Keys | list of block key hint | NONE | [] | The key hints, in order. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=keys].Keys[]: key hint

One key hint: a key with a text, or an action of the craft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Key | string | NONE | "" | The name of a key binding (key.mcs.bind.exit) or of a key (key.keyboard.j). Required when Action is absent. |
| Text | string | NONE | "" | What the key does. If Action is set and this text is empty, the hint shows the label of the action. Required when Action is absent. |
| Action | string | NONE | "" | The id of a key action of the craft, from "Actions". The hint always shows the current key of this action. |

## $.Layers[][Type=no_signal]: no_signal layer

While the picture is held: the last picture of the source, or black.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=pod]: pod layer

The direction of the camera from the hull and its field of view, for the channel that shows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=rounds]: rounds layer

This layer draws nothing. It gives the mounts their names on the ammo card and on the item.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Labels | map of string | NONE | {} | The name of each mount, by mount id. A mount that is not in the list shows the name of its round. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=sticks]: sticks layer

The two sticks of the player as crosses with a dot, above the hotbar.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=tracks]: tracks layer

This layer draws nothing. The craft card shows the tracks of the craft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=vector]: vector layer

A reticle of lines: a target box, arms, a compass and a pitch pointer.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |

## $.Layers[][Type=mymod:name]: add-on layer

A layer that an add-on draws.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Type | string | NONE | required | The id of the layer, with the name of its mod, for example mymod:compass. |
| ThirdPerson | boolean | NONE | false | If true, the layer also shows outside first person. |
| Window | boolean | NONE | false | If true, the layer covers the full window, not only the picture of the camera. |
| Settings | object | NONE | absent | The settings of a behaviour of an add-on. The mod of the behaviour declares the keys. This key is permitted only beside the id of an add-on, for example mymod:nova. |

## Removed keys

- $.Layers[][Type=airframe].Module: use Type
- $.Layers[][Type=anvis].Module: use Type
- $.Layers[][Type=anvis].Style.PitchPx: use PitchSpacing
- $.Layers[][Type=boot].Module: use Type
- $.Layers[][Type=cells].Module: use Type
- $.Layers[][Type=cyclic].Module: use Type
- $.Layers[][Type=detector].Module: use Type
- $.Layers[][Type=gunner].Module: use Type
- $.Layers[][Type=keys].Module: use Type
- $.Layers[][Type=no_signal].Module: use Type
- $.Layers[][Type=pod].Module: use Type
- $.Layers[][Type=rounds].Module: use Type
- $.Layers[][Type=sticks].Module: use Type
- $.Layers[][Type=tracks].Module: use Type
- $.Layers[][Type=vector].Module: use Type
