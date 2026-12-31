# propulsors

## $[Type=propeller]: propeller

A propeller or a rotor.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | absent | The bone that gives the push. Without At, the push is at the centre of its collision boxes, or at its pivot. |
| At | vector [x,y,z] in model px | PIXELS | absent | The point of the push. |
| Axis | vector [x,y,z] | NONE | required | The direction of the push along the axes of the model. |
| RotorDiameter | number 2.54..25400 | MILLIMETRES | required | The diameter of the propeller. |
| BladePitch | number -25400..25400 | MILLIMETRES | absent | How far the propeller moves forward in one turn without slip. It is necessary if Collective is absent. |
| Blades | integer 1..12 | NONE | 2 | The number of blades. |
| Mass | number 0.0001..1000 | KG | absent | The mass of the propeller. If the key is absent, it comes from RotorDiameter and Blades. |
| ThrustCoefficient | number 0..5 | NONE | absent | The thrust coefficient when the craft does not move. If the key is absent, it comes from the pitch. |
| PowerCoefficient | number 0..5 | NONE | absent | The power coefficient when the craft does not move. If the key is absent, it comes from the pitch. |
| ZeroThrustAdvance | number 0..5 | NONE | absent | The advance ratio at which the propeller gives no thrust. If the key is absent, it comes from the pitch. |
| ReverseThrust | number 0..1 | NONE | 0.65 | The part of the thrust that stays when the propeller turns backward. |
| Spin | integer -1..1 | NONE | 0 | The direction of the turn: 1 or -1. 0 uses Spin of the unit. |
| Collective | block Collective | NONE | absent | Makes it a rotor whose blade angle changes with the lever. |
| Cyclic | number 0..45 | DEGREES | 0.0 | How far the rotor tilts its thrust for pitch and roll. |
| GroundEffect | number 0..2 | NONE | 0.0 | How strongly the air between a rotor and the ground slows a descent. 1 is a real rotor. It needs Collective and Cyclic. |

## $[Type=propeller].Collective: Collective

The range of the blade angle of a rotor.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Min | number -90..90 | DEGREES | required | The blade angle at the lowest position of the lever. |
| Max | number -90..90 | DEGREES | required | The blade angle at the highest position of the lever. |

## $[Type=nozzle]: nozzle

The nozzle of a rocket or a jet engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | absent | The bone that gives the push. Without At, the push is at the centre of its collision boxes, or at its pivot. |
| At | vector [x,y,z] in model px | PIXELS | absent | The point of the push. |
| Axis | vector [x,y,z] | NONE | required | The direction of the push along the axes of the model. |
| Vector | number 0..45 | DEGREES | 0.0 | How far the nozzle turns the thrust. |

## $[Type=track]: track

A trackthat the engine turns through a drive of Drive.Gear.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | absent | The bone that gives the push. Without At, the push is at the centre of its collision boxes, or at its pivot. |
| At | vector [x,y,z] in model px | PIXELS | absent | The point of the push. |
| Axis | vector [x,y,z] | NONE | required | The direction of the push along the axes of the model. |
| Drive | string | NONE | required | The id of the drive in Drive.Gear. |

## $[Type=wheel]: wheel

A wheelthat the engine turns through a drive of Drive.Gear.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | absent | The bone that gives the push. Without At, the push is at the centre of its collision boxes, or at its pivot. |
| At | vector [x,y,z] in model px | PIXELS | absent | The point of the push. |
| Axis | vector [x,y,z] | NONE | required | The direction of the push along the axes of the model. |
| Drive | string | NONE | required | The id of the drive in Drive.Gear. |

## $[Type=water]: water

A water jet. It pushes only while its point is in a liquid.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | absent | The bone that gives the push. Without At, the push is at the centre of its collision boxes, or at its pivot. |
| At | vector [x,y,z] in model px | PIXELS | absent | The point of the push. |
| Axis | vector [x,y,z] | NONE | required | The direction of the push along the axes of the model. |
| Thrust | number 0..1000000000 | NEWTONS | required | The thrust at full throttle. |
| Steer | block Steer | NONE | {"Angle":0.0} | How far the jet turns with the steering of the player. |

## $[Type=water].Steer: Steer

How far the water jet turns.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number 0..90 | DEGREES | required | The largest angle to each side. |

## Removed keys

- $[Type=propeller].Kind: use Type
- $[Type=propeller].Id: use From
- $[Type=propeller].Diameter: use RotorDiameter, in mm
- $[Type=propeller].Pitch: use BladePitch, in mm
- $[Type=propeller].MassGrams: use Mass, in kg
- $[Type=propeller].CyclicDeg: use Cyclic
- $[Type=nozzle].Kind: use Type
- $[Type=nozzle].Id: use From
- $[Type=nozzle].VectorDeg: use Vector
- $[Type=track].Kind: use Type
- $[Type=track].Id: use From
- $[Type=track].RadiusM: delete this key. The radius comes from the drive's wheels.
- $[Type=wheel].Kind: use Type
- $[Type=wheel].Id: use From
- $[Type=wheel].RadiusM: delete this key. The radius comes from the drive's wheels.
- $[Type=water].Kind: use Type
- $[Type=water].Id: use From
- $[Type=water].ThrustN: use Thrust
- $[Type=water].Steer.Deg: use Angle
