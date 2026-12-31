# devices

## $: device

What a device can do, and its model on a player.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Video | block Video | NONE | absent | The device shows the picture of a craft. Channels is the number of craft that it can have at the same time, from 1 to 8 (default 1). |
| Receive | block Receive | NONE | absent | The device is a receiver. Transmitters is the list of device ids that can control the craft. If it is absent, all can. If it is empty, none can. |
| Noise | block jammer | NONE | absent | The device is a jammer. On a craft or an object, its field moves with it while the switch "jammer" is on. |
| Radar | block radar | NONE | absent | The device is a radar. |
| Command | block command | NONE | absent | The device controls a fire net. |
| Fiber | block fiber | NONE | absent | The device controls the craft through a fibre line. |
| Detector | block detector | NONE | absent | The device feels metal near it: the variable "detector". |
| Model | block part model | NONE | absent | The model of the device on the player. It has no Decor, and its Layers have no While. |

## $.Noise: jammer

The field in which a jammer stops the radio.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Shape | shape: ring, ball | NONE | "ring" | The form of the field. A ring is clean in its middle, at the jammer. A ball also covers the jammer: the radio is dead in the inner half of its radius. |
| Major | number 0..512 | BLOCKS | 40.0 | The radius of the ring, to the middle of its tube, or the radius of the ball. |
| Minor | number 0..512 | BLOCKS | 20.0 | The radius of the tube of a ring. A ball does not use it. |
| VerticalScale | number 0.01..64 | NONE | 1.0 | The height of the field as a multiple of its width. |
| HeightOffset | number -256..256 | BLOCKS | 0.0 | The height of the middle of the field above the jammer. |
| Channels | list of integer 1..8 | NONE | [] | The channels that the jammer stops. If the list is empty, it stops all channels. |

## $.Radar: radar

A radar antenna that turns, and how it finds targets.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Range | number 1..4096 | BLOCKS | 500.0 | The largest distance at which the radar finds a target. |
| Power | number 0..1000000000 | NONE | 100.0 | The transmit power, in watts. |
| Gain | number -20..80 | DECIBELS | 30.0 | The gain of the antenna. |
| Frequency | number 100000000..100000000000 | PER_SECOND | 1.0E10 | The carrier frequency. |
| NoiseFigure | number 0..30 | DECIBELS | 3.0 | The noise figure of the receiver. |
| Bandwidth | number 1000..1000000000 | NONE | 1000000.0 | The bandwidth of the receiver, in hertz. |
| Losses | number 0..60 | DECIBELS | 6.0 | The losses in the radar. |
| FalseAlarm | number 1.0E-12..0.1 | NONE | 1.0E-6 | The probability of a false alarm. A lower value makes a weak target more difficult to find. |
| Elevation | [min, max] degrees -90..90 | DEGREES | [-90.0,90.0] | The lowest and the highest elevation of the beam. |
| MinRadialSpeed | number 0..200 | BLOCKS_PER_SECOND | 0.0 | The lowest speed to or from the radar at which it finds a target. 0 also finds targets that do not move. |
| BeamWidth | number 0.1..360 | DEGREES | 20.0 | The width of the beam. |
| Revolution | number 0.1..120 | SECONDS | 4.0 | The time of one turn of the antenna. |
| Direction | integer -1..1 | NONE | 1 | The direction in which the antenna turns: 1 or -1. 0 is an antenna that does not turn. |
| AntennaBone | model bone | NONE | absent | The bone of the antenna, which turns. |
| RangeError | number 0..512 | BLOCKS | 3.0 | The error of the distance to a target (one standard deviation). |
| AngleError | number 0..57.295779513082316 | DEGREES | 0.3437746770784939 | The error of the direction to a target (one standard deviation). |
| MinAltitude | number 0..512 | BLOCKS | 0.0 | The height above the ground below which the ground makes the echo of a target weaker. 0 has no effect. |
| Band | "radar" or "optical" | NONE | "radar" | radar: finds a target by its echo. optical: finds a target that it can see. |
| Targets | list of "air", "ground" | NONE | ["air"] | The types of targets that the radar finds. |

## $.Command: command

A fire net, in which this device gives targets to the guns.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| LinkRange | number 1..10000 | BLOCKS | 1000.0 | The largest distance between the device and a gun of the net. |
| Period | number 0.05..5, rounded to a tick (1/20) | SECONDS | 0.25 | The time between two decisions of the net. |
| InnerRing | number 0..5000 | BLOCKS | 0.0 | The net attacks a target that is nearer to a gun than this distance without an order from a player. 0 has no effect. |
| GunsPerTarget | integer 1..8 | NONE | 1 | The largest number of guns for one target while other guns have none. |
| Assess | number 0..30 | SECONDS | 1.5 | How long a gun waits after a salvo before the net examines the target. |
| MaxSalvos | integer 1..100 | NONE | 4 | The largest number of salvos of one gun at one target. After that, the target goes to a different gun. |
| Fire | "burst" or "hold" | NONE | "burst" | burst: a gun fires salvos of a set length. hold: a gun fires for as long as the net orders it. |
| Radio | boolean | NONE | true | If true, the net writes its reports in the chat as radio messages. |

## $.Fiber: fiber

A fibre line that comes off a spool and connects the craft to its operator.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Length | number 1..20000 | BLOCKS | 5000.0 | The length of the line on the spool. |
| Spool | "craft" or "operator" | NONE | "craft" | Where the spool is: on the craft or at the operator. |
| Diameter | number 0.01..20 | MILLIMETRES | 0.9 | The diameter of the line. |
| LinearMass | number 1.0E-5..1 | KG_PER_METRE | 6.0E-4 | The mass of the line for its length. |
| SpoolDragForce | number 0..1000 | NEWTONS | 1.0 | The force that pulls the line off the spool. |
| BreakForce | number 0.1..100000 | NEWTONS | 60.0 | The force that breaks the line. |
| MaxBend | number 0..180 | DEGREES | 75.0 | If the craft turns back into its line by more than this angle, the line pulls against the craft. 180 has no effect. |
| KinkForce | number 0..1000 | NEWTONS | 10.0 | The largest force of the line against the craft when the craft turns back. 0 has no effect. |
| Segment | number 0.1..4 | BLOCKS | 0.5 | The length of one segment of the line in the simulation. |
| FadeDuration | number 0..86400 | SECONDS | 600.0 | How long a broken line stays in the world. |
| Look | block fiber look | NONE | {} | How the line looks. |

## $.Fiber.Look: fiber look

How the fibre line looks.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Thickness | number 0.001..50 | MILLIMETRES | 3.0 | The thickness of the line in the picture. |
| Width | number 0..8 | PIXELS | 1.5 | The smallest width of the line on the screen. |
| Color | "#RRGGBB" | NONE | "#E8F0F4" | The colour of the line. |
| Alpha | number 0..1 | NONE | 1.0 | The opacity of the line. |
| Glint | number 0..10 | NONE | 0.35 | The brightness of the reflection of the sun on the line. |
| GlintSharpness | number 1..10000 | NONE | 1500.0 | How small the reflection is. A higher value makes it shorter. |
| GlintSpread | number 0..5 | NONE | 0.02 | The brightness of the weak light around the reflection. |
| GlintBloom | number 0..10 | NONE | 0.5 | How much wider the line is at the reflection. |
| Sparkle | number 0..45 | NONE | 4.0 | The largest random angle that breaks the reflection into small sparks, in degrees. |

## $.Detector: detector

A detector of the metal in placed objects.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Reach | number 0.1..64 | BLOCKS | 2.5 | The largest distance at which it feels metal. |
| HalfAngle | number 1..180 | DEGREES | 45.0 | The half angle of the cone in front of the carrier. |

## $.Model: part model

The model of a part, its texture and the bones that are drawn.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| File | string | NONE | required | The model file, relative to the pack. |
| Texture | string | NONE | required | The texture file, relative to the pack. |
| Bone | model bone | NONE | "" | The game draws only this bone and its children. The part then has no collision shape from File. If the key is absent, all bones are drawn. |
| HideBones | list of model bone | NONE | [] | The game does not draw these bones and their children. The collision shape does not change. |
| Layers | list of block texture layer | NONE | [] | Textures that lie on the texture of the model, the first one lowest. Each one shows while its condition is true. At most 8. The conditions read the variables of the craft. |
| Decor | list of decor models | NONE | [] | Models that lie on this model, each with its own texture. At most 8. |

## $.Model.Layers[]: texture layer

One texture that lies on the texture of a model.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the layer, in the form [a-z0-9_]+. Two layers cannot have the same id. |
| Texture | string | NONE | required | The texture file of the layer. Where it is clear, the texture below shows. |
| While | condition block | NONE | {} | The layer shows while this condition is true. If the key is absent, it always shows. |

## $.Model.Decor[]: decor model

One model that lies on a model. It has no mass and no collision.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the row, in the form [a-z0-9_]+. Two rows cannot have the same id. |
| File | string | NONE | required | The model file, relative to the pack. |
| Texture | string | NONE | required | The texture file, relative to the pack. |
| Attach | block Attach | NONE | absent | The place on the model below. If the key is absent, it is the origin of that model. |
| While | condition block | NONE | {} | The model shows while this condition is true. If the key is absent, it always shows. |

## $.Model.Decor[].Attach: Attach

A place relative to a bone of the model.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone. |
| Offset | offset vector | PIXELS | [0.0,0.0,0.0] | Moves the thing from the bone. |
| Rotation | rotation vector | DEGREES | [0.0,0.0,0.0] | Turns the thing around the X, Y and Z axes. |
| Scale | number 0.01..100.0 | NONE | 1.0 | The scale. |

## Removed keys

- $.Texture: use Model.Texture
- $.Radar.Threshold: write "Power", "Gain", "Frequency", "NoiseFigure", "Bandwidth", "Losses" and "FalseAlarm"
- $.Radar.PositionErrorM: use "RangeError" along the line of sight and "AngleError" across it
- $.Radar.PowerW: use Power
- $.Radar.GainDb: use Gain
- $.Radar.FrequencyGHz: use Frequency
- $.Radar.NoiseFigureDb: use NoiseFigure
- $.Radar.BandwidthMHz: use Bandwidth
- $.Radar.LossesDb: use Losses
- $.Radar.ElevationDeg: use Elevation
- $.Radar.MinRadialSpeedMs: use MinRadialSpeed
- $.Radar.BeamWidthDeg: use BeamWidth
- $.Radar.RevolutionSeconds: use Revolution
- $.Radar.RangeErrorM: use RangeError
- $.Radar.AngleErrorMrad: use AngleError
- $.Radar.Kind: use Band
- $.Command.LinkRangeM: use LinkRange
- $.Command.PeriodTicks: use Period, in seconds
- $.Command.InnerRingM: use InnerRing
- $.Command.AssessSeconds: use Assess
- $.Fiber.LengthM: use Length
- $.Fiber.DiameterMm: use Diameter
- $.Fiber.KgPerKm: use LinearMass, in kg per block
- $.Fiber.SpoolDragN: use SpoolDragForce
- $.Fiber.BreakN: use BreakForce
- $.Fiber.MaxBendDeg: use MaxBend
- $.Fiber.KinkN: use KinkForce
- $.Fiber.SegmentM: use Segment
- $.Fiber.FadeSeconds: use FadeDuration
- $.Fiber.Look.WidthMm: use Thickness
- $.Fiber.Look.WidthPx: use Width
- $.Model.Layers[].Mount: use Model.Layers of the round
