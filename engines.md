# engines

## $[Type=electric]: electric engine

An electric motor with its speed controller.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Drive | block Drive | NONE | required | The power, the speeds and the battery. |
| Electric | block Electric | NONE | {} | The electrical values of the motor. |
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | {} | The times to start and to stop. |

## $[Type=electric].Drive: Drive

The power, the speeds and the battery.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Power | number 0..1000000 | KILOWATTS | absent | The power of the engine. If the key is absent, it is 0. |
| Revs | block Revs | NONE | required | The speeds of the engine. |
| Inertia | number 0..1000 | KG_M2 | absent | How strongly the rotor resists a change of speed. If the key is absent, it is 0. |
| Reversible | boolean | NONE | false | The motor can also turn in the other direction. |
| Store | string | NONE | required | The id of the battery in Stores. |
| SpeedConstant | number 1..100000 | RPM_PER_VOLT | required | How fast the motor turns for each volt without a load. |

## $[Type=electric].Drive.Revs: Revs

The speeds of the engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Idle | number 0..1000000 | RPM | absent | The speed at idle. If the key is absent, it comes from the type of the engine. |
| Max | number 1..1000000 | RPM | required | The highest speed. |

## $[Type=electric].Electric: Electric

The electrical values of the motor.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Resistance | number 0.1..10000 | MILLIOHMS | absent | The resistance of the motor and its controller. If the key is absent, it comes from SpeedConstant. |
| NoLoadCurrent | number 0..50 | AMPERES | 1.0 | The current without a load. |
| MaxCurrent | number 0.1..2000 | AMPERES | 60.0 | The largest current. |
| ControllerEfficiency | number 0.1..1 | NONE | 0.95 | The part of the power that the speed controller gives to the motor. |

## $[Type=electric].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 60.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 30.0 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $[Type=electric].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $[Type=electric].Effects.Exhaust.Particles[]: particle

One particle that a cue, a round or a craft makes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Type | smoke, flame, bubble, break, generic, streak | NONE | "generic" | The preset of the motion and the look. generic has none, break is a piece of a block, streak is a long spark. |
| SpawningOrientation | entity, world, motion, facing | NONE | "world" | The frame of Position and StartVelocity: the world, the forward direction of the source (entity), its motion, or out of the struck surface (facing). |
| RenderingOrientation | fixed, player, yaxis, motion, decal | NONE | absent | How the picture turns: player looks at the camera, fixed uses Rotation, motion follows the movement. If it is absent, a streak uses motion and other types use player. |
| SpawnEveryTick | boolean | NONE | false | If true, the source makes particles in each tick while it operates. |
| Bright | boolean | NONE | absent | If true, the particle has full brightness in the dark. If it is absent, only a flame has it. |
| Blended | boolean | NONE | false | If true, the particle adds its colour to the background as light. |
| DaytimeReductionFactor | number 0.0..1.0 | NONE | 0.0 | The share of the opacity that the particle loses at noon under a clear sky. 0 has no effect. |
| DaytimeScaleFactor | number 0.0..1.0 | NONE | 0.0 | The share of the size that the particle loses at noon under a clear sky. 0 has no effect. |
| StopsOnGround | boolean | NONE | false | If true, the particle stops when it is on the ground. |
| IgnoreCollision | boolean | NONE | false | If true, the particle goes through blocks. |
| SlidesOnGround | boolean | NONE | false | If true, the particle slides along a block that it touches. If false, the contact stops it. |
| WindScale | number 0.0..2.0 | NONE | 0.0 | How much of the wind carries the particle. 1 moves it with the air. 0 does not move it. |
| Quantity | integer 1..512 | NONE | 1 | The number of particles that the source makes at one time. |
| Spacing | number 0.0..64.0 | BLOCKS | 0.0 | The source makes a particle each time it moves this distance. 0 uses the time. |
| Lifetime | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The life of a particle. 0 uses the life of its type. |
| LifetimeVariation | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The largest random time that is added to Lifetime or taken from it. |
| MotionDuration | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which StartVelocity decreases to zero. 0 has no effect. |
| Transparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the start. 0 is the same as an absent key: the particle is opaque, but with ToTransparency it starts fully transparent. |
| ToTransparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the end. A small negative value is fully transparent. 0 is the same as an absent key: the opacity stays at Transparency. |
| OpacityFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes visible at the start. |
| OpacityFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes transparent at the end. |
| Scale | number 0.0..1024.0 | BLOCKS | 0.0 | The size of the picture. If HitboxSize is absent, the size of the type multiplies it (0.2, or 0.1 for break). |
| ToScale | number 0.0..1024.0 | BLOCKS | 0.0 | The size at the end. 0 keeps the size. |
| ScaleFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle grows at the start. |
| ScaleFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes smaller at the end. |
| HitboxSize | number 0.01..4, or 0 | BLOCKS | 0.0 | The size of the collision box. 0 uses the size of the type (0.2, or 0.1 for break). |
| Texture | string | NONE | absent | The texture of the particle. If it is absent, the texture of the type applies. |
| TextureList | list of string | NONE | [] | The textures of the particle, in order. Without FrameIntervals, the particle shows only one of them. |
| FrameIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each texture of TextureList shows. The times repeat. |
| RandomTexture | boolean | NONE | false | If true, the particle starts at a random texture of TextureList. |
| Color | RGB hex or [r,g,b] | NONE | "#ffffff" | The colour of the particle. |
| ToColor | RGB hex or [r,g,b] | NONE | absent | The colour at the end. If it is absent, the colour does not change. |
| ColorList | list of RGB hex or [r,g,b] | NONE | [] | The colours of the particle, in order. UseBlockColor replaces them. |
| ColorIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each colour of ColorList shows. The times repeat. |
| RandomColor | boolean | NONE | false | If true, the particle starts at a random colour of ColorList. |
| Position | vector [x,y,z] | BLOCKS | absent | The position from the source, in the frame of SpawningOrientation. |
| AngularSpeed | vector [x,y,z] | DEGREES_PER_SECOND | absent | The speed of the spin. A fixed picture uses all three axes, and other pictures use only z. |
| VelocityVariation | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest random speed that is added to StartVelocity or taken from it, for each axis. If it is absent, it is 0.4. |
| InheritedShare | vector [x,y,z] | NONE | absent | The share of the speed of the source that the particle gets, for each axis. If it is absent, the particle gets no speed from the source. |
| StartVelocity | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The speed at the start, in the frame of SpawningOrientation. |
| Acceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the world. |
| RelativeAcceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the movement of the particle. |
| SpeedLimit | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest speed for each axis. If it is absent, there is no limit. |
| UseBlockColor | boolean | NONE | false | If true, the particle has the map colour of the struck block or of the block below. The colour replaces Color, ToColor and ColorList. |
| GetBlockPropertiesFromGround | boolean | NONE | false | If true, the particle uses the block on the ground below its start point, for its texture and for UseBlockColor. |
| Emission | block Emission | NONE | absent | The light and the heat that the particle gives. If it is absent, it gives none. |
| Rotation | vector [x,y,z] | DEGREES | absent | The rotation at the start for each axis, if RenderingOrientation is fixed. |
| RotationVariation | vector [x,y,z] | DEGREES | absent | The largest random angle that is added to Rotation or taken from it, for each axis. |

## $[Type=electric].Effects.Sounds: sound

A sound and how far players hear it. It has a Sample or Layers.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Loudness | number 40.0..200.0 | DECIBELS | required | How loud the source is at a distance of 1 metre. A louder sound goes farther. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| Pilot | block pilot sound | NONE | absent | What the player in the craft hears. If the key is absent, it is this sound. |
| Mix | mix: bands, engine | NONE | "bands" | How the repeated layers mix: "bands" for usual sounds, "engine" for an engine with a start and a stop. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | For "engine", how long the start takes. 0 uses the length of the start sound. For "bands", the time in which the sound becomes loud. |
| At | point [x, y, z] | PIXELS | absent | The point of the model where the sound is. If the key is absent, it is the origin of the model. |
| Doppler | number 0.0..4.0 | NONE | 1.0 | How strongly the pitch changes with the speed of the craft and the player. 0 turns this off. |
| Heat | block sound heat | NONE | absent | Changes the sound of a shot with a variable. If the key is absent, all shots sound the same. |
| Radius | number 0.0..16.0 | BLOCKS | 1.0 | The size of the source. A player in this radius hears the sound from all sides. |
| Voices | integer 1..64 | NONE | 8 | How many of this sound can play at the same time. |
| PitchSpread | number 0.0..0.5 | NONE | 0.0 | The largest random change of the pitch, as a part of the pitch. |
| Cabin | boolean | NONE | false | The sound is in the cab. A player outside hears it through the walls. |
| QuietBelow | number 0.0..1.0 | SHARE | 0.3 | For the engine of a helicopter: under this share of the full rotor speed, the sound gets quiet. 0 turns this off. |
| StallFade | number 0.05..10.0 | SECONDS | 1.0 | For the engine of a helicopter: how long the sound takes to die away when a block stops the rotor or the rotor breaks. |

## $[Type=electric].Effects.Sounds.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=electric].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=electric].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=electric].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=electric].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=electric].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=electric].Effects.Sounds.Pilot: pilot sound

What the player in the craft hears.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | The time in which a repeated sound becomes loud. |

## $[Type=electric].Effects.Sounds.Pilot.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=electric].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=electric].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=electric].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=electric].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=electric].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=electric].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $[Type=electric].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $[Type=electric].Timing: Timing

The times to start and to stop.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| StartDuration | number 0..60 | SECONDS | 0.0 | How long a start takes. The engine gives no power until it ends. 0 starts immediately. |
| StopDuration | number 0..60 | SECONDS | 0.0 | How long a stop takes. The player cannot start the engine until it ends. 0 stops immediately. |

## $[Type=piston]: piston engine

A petrol engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Drive | block Drive | NONE | required | The power, the speeds and the fuel. |
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | {} | The times to start and to stop. |

## $[Type=piston].Drive: Drive

The power, the speeds and the fuel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Power | number 0.01..100000 | KILOWATTS | required | The power of the engine. |
| Revs | block Revs | NONE | required | The speeds of the engine. |
| Inertia | number 0..1000 | KG_M2 | absent | How strongly the engine resists a change of speed. If the key is absent, it comes from Power. |
| Store | string | NONE | required | The id of the fuel tank in Stores. |
| Consumption | number 50..2000 | GRAMS_PER_KWH | 350.0 | How much fuel the engine burns for its power. |
| Friction | number 0..1 | NONE | 0.08 | The part of the largest torque that friction takes at the highest speed. |

## $[Type=piston].Drive.Revs: Revs

The speeds of the engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Idle | number 0..1000000 | RPM | absent | The speed at idle. If the key is absent, it comes from the type of the engine. |
| PeakTorque | number 1..1000000 | RPM | absent | The speed with the largest torque. If the key is absent, it comes from Max. |
| Max | number 1..1000000 | RPM | required | The highest speed. |

## $[Type=piston].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 250.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 20.0 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $[Type=piston].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $[Type=piston].Effects.Exhaust.Particles[]: particle

One particle that a cue, a round or a craft makes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Type | smoke, flame, bubble, break, generic, streak | NONE | "generic" | The preset of the motion and the look. generic has none, break is a piece of a block, streak is a long spark. |
| SpawningOrientation | entity, world, motion, facing | NONE | "world" | The frame of Position and StartVelocity: the world, the forward direction of the source (entity), its motion, or out of the struck surface (facing). |
| RenderingOrientation | fixed, player, yaxis, motion, decal | NONE | absent | How the picture turns: player looks at the camera, fixed uses Rotation, motion follows the movement. If it is absent, a streak uses motion and other types use player. |
| SpawnEveryTick | boolean | NONE | false | If true, the source makes particles in each tick while it operates. |
| Bright | boolean | NONE | absent | If true, the particle has full brightness in the dark. If it is absent, only a flame has it. |
| Blended | boolean | NONE | false | If true, the particle adds its colour to the background as light. |
| DaytimeReductionFactor | number 0.0..1.0 | NONE | 0.0 | The share of the opacity that the particle loses at noon under a clear sky. 0 has no effect. |
| DaytimeScaleFactor | number 0.0..1.0 | NONE | 0.0 | The share of the size that the particle loses at noon under a clear sky. 0 has no effect. |
| StopsOnGround | boolean | NONE | false | If true, the particle stops when it is on the ground. |
| IgnoreCollision | boolean | NONE | false | If true, the particle goes through blocks. |
| SlidesOnGround | boolean | NONE | false | If true, the particle slides along a block that it touches. If false, the contact stops it. |
| WindScale | number 0.0..2.0 | NONE | 0.0 | How much of the wind carries the particle. 1 moves it with the air. 0 does not move it. |
| Quantity | integer 1..512 | NONE | 1 | The number of particles that the source makes at one time. |
| Spacing | number 0.0..64.0 | BLOCKS | 0.0 | The source makes a particle each time it moves this distance. 0 uses the time. |
| Lifetime | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The life of a particle. 0 uses the life of its type. |
| LifetimeVariation | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The largest random time that is added to Lifetime or taken from it. |
| MotionDuration | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which StartVelocity decreases to zero. 0 has no effect. |
| Transparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the start. 0 is the same as an absent key: the particle is opaque, but with ToTransparency it starts fully transparent. |
| ToTransparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the end. A small negative value is fully transparent. 0 is the same as an absent key: the opacity stays at Transparency. |
| OpacityFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes visible at the start. |
| OpacityFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes transparent at the end. |
| Scale | number 0.0..1024.0 | BLOCKS | 0.0 | The size of the picture. If HitboxSize is absent, the size of the type multiplies it (0.2, or 0.1 for break). |
| ToScale | number 0.0..1024.0 | BLOCKS | 0.0 | The size at the end. 0 keeps the size. |
| ScaleFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle grows at the start. |
| ScaleFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes smaller at the end. |
| HitboxSize | number 0.01..4, or 0 | BLOCKS | 0.0 | The size of the collision box. 0 uses the size of the type (0.2, or 0.1 for break). |
| Texture | string | NONE | absent | The texture of the particle. If it is absent, the texture of the type applies. |
| TextureList | list of string | NONE | [] | The textures of the particle, in order. Without FrameIntervals, the particle shows only one of them. |
| FrameIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each texture of TextureList shows. The times repeat. |
| RandomTexture | boolean | NONE | false | If true, the particle starts at a random texture of TextureList. |
| Color | RGB hex or [r,g,b] | NONE | "#ffffff" | The colour of the particle. |
| ToColor | RGB hex or [r,g,b] | NONE | absent | The colour at the end. If it is absent, the colour does not change. |
| ColorList | list of RGB hex or [r,g,b] | NONE | [] | The colours of the particle, in order. UseBlockColor replaces them. |
| ColorIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each colour of ColorList shows. The times repeat. |
| RandomColor | boolean | NONE | false | If true, the particle starts at a random colour of ColorList. |
| Position | vector [x,y,z] | BLOCKS | absent | The position from the source, in the frame of SpawningOrientation. |
| AngularSpeed | vector [x,y,z] | DEGREES_PER_SECOND | absent | The speed of the spin. A fixed picture uses all three axes, and other pictures use only z. |
| VelocityVariation | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest random speed that is added to StartVelocity or taken from it, for each axis. If it is absent, it is 0.4. |
| InheritedShare | vector [x,y,z] | NONE | absent | The share of the speed of the source that the particle gets, for each axis. If it is absent, the particle gets no speed from the source. |
| StartVelocity | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The speed at the start, in the frame of SpawningOrientation. |
| Acceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the world. |
| RelativeAcceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the movement of the particle. |
| SpeedLimit | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest speed for each axis. If it is absent, there is no limit. |
| UseBlockColor | boolean | NONE | false | If true, the particle has the map colour of the struck block or of the block below. The colour replaces Color, ToColor and ColorList. |
| GetBlockPropertiesFromGround | boolean | NONE | false | If true, the particle uses the block on the ground below its start point, for its texture and for UseBlockColor. |
| Emission | block Emission | NONE | absent | The light and the heat that the particle gives. If it is absent, it gives none. |
| Rotation | vector [x,y,z] | DEGREES | absent | The rotation at the start for each axis, if RenderingOrientation is fixed. |
| RotationVariation | vector [x,y,z] | DEGREES | absent | The largest random angle that is added to Rotation or taken from it, for each axis. |

## $[Type=piston].Effects.Sounds: sound

A sound and how far players hear it. It has a Sample or Layers.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Loudness | number 40.0..200.0 | DECIBELS | required | How loud the source is at a distance of 1 metre. A louder sound goes farther. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| Pilot | block pilot sound | NONE | absent | What the player in the craft hears. If the key is absent, it is this sound. |
| Mix | mix: bands, engine | NONE | "bands" | How the repeated layers mix: "bands" for usual sounds, "engine" for an engine with a start and a stop. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | For "engine", how long the start takes. 0 uses the length of the start sound. For "bands", the time in which the sound becomes loud. |
| At | point [x, y, z] | PIXELS | absent | The point of the model where the sound is. If the key is absent, it is the origin of the model. |
| Doppler | number 0.0..4.0 | NONE | 1.0 | How strongly the pitch changes with the speed of the craft and the player. 0 turns this off. |
| Heat | block sound heat | NONE | absent | Changes the sound of a shot with a variable. If the key is absent, all shots sound the same. |
| Radius | number 0.0..16.0 | BLOCKS | 1.0 | The size of the source. A player in this radius hears the sound from all sides. |
| Voices | integer 1..64 | NONE | 8 | How many of this sound can play at the same time. |
| PitchSpread | number 0.0..0.5 | NONE | 0.0 | The largest random change of the pitch, as a part of the pitch. |
| Cabin | boolean | NONE | false | The sound is in the cab. A player outside hears it through the walls. |
| QuietBelow | number 0.0..1.0 | SHARE | 0.3 | For the engine of a helicopter: under this share of the full rotor speed, the sound gets quiet. 0 turns this off. |
| StallFade | number 0.05..10.0 | SECONDS | 1.0 | For the engine of a helicopter: how long the sound takes to die away when a block stops the rotor or the rotor breaks. |

## $[Type=piston].Effects.Sounds.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=piston].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=piston].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=piston].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=piston].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=piston].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=piston].Effects.Sounds.Pilot: pilot sound

What the player in the craft hears.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | The time in which a repeated sound becomes loud. |

## $[Type=piston].Effects.Sounds.Pilot.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=piston].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=piston].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=piston].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=piston].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=piston].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=piston].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $[Type=piston].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $[Type=piston].Timing: Timing

The times to start and to stop.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| StartDuration | number 0..60 | SECONDS | 0.0 | How long a start takes. The engine gives no power until it ends. 0 starts immediately. |
| StopDuration | number 0..60 | SECONDS | 0.0 | How long a stop takes. The player cannot start the engine until it ends. 0 stops immediately. |

## $[Type=diesel]: diesel engine

A diesel engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Drive | block Drive | NONE | required | The power, the speeds and the fuel. |
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | {} | The times to start and to stop. |

## $[Type=diesel].Drive: Drive

The power, the speeds and the fuel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Power | number 0.01..100000 | KILOWATTS | required | The power of the engine. |
| Revs | block Revs | NONE | required | The speeds of the engine. |
| Inertia | number 0..1000 | KG_M2 | absent | How strongly the engine resists a change of speed. If the key is absent, it comes from Power. |
| Store | string | NONE | required | The id of the fuel tank in Stores. |
| Consumption | number 50..2000 | GRAMS_PER_KWH | 220.0 | How much fuel the engine burns for its power. |
| Friction | number 0..1 | NONE | 0.08 | The part of the largest torque that friction takes at the highest speed. |

## $[Type=diesel].Drive.Revs: Revs

The speeds of the engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Idle | number 0..1000000 | RPM | absent | The speed at idle. If the key is absent, it comes from the type of the engine. |
| PeakTorque | number 1..1000000 | RPM | absent | The speed with the largest torque. If the key is absent, it comes from Max. |
| Max | number 1..1000000 | RPM | required | The highest speed. |

## $[Type=diesel].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 350.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 20.0 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $[Type=diesel].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $[Type=diesel].Effects.Exhaust.Particles[]: particle

One particle that a cue, a round or a craft makes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Type | smoke, flame, bubble, break, generic, streak | NONE | "generic" | The preset of the motion and the look. generic has none, break is a piece of a block, streak is a long spark. |
| SpawningOrientation | entity, world, motion, facing | NONE | "world" | The frame of Position and StartVelocity: the world, the forward direction of the source (entity), its motion, or out of the struck surface (facing). |
| RenderingOrientation | fixed, player, yaxis, motion, decal | NONE | absent | How the picture turns: player looks at the camera, fixed uses Rotation, motion follows the movement. If it is absent, a streak uses motion and other types use player. |
| SpawnEveryTick | boolean | NONE | false | If true, the source makes particles in each tick while it operates. |
| Bright | boolean | NONE | absent | If true, the particle has full brightness in the dark. If it is absent, only a flame has it. |
| Blended | boolean | NONE | false | If true, the particle adds its colour to the background as light. |
| DaytimeReductionFactor | number 0.0..1.0 | NONE | 0.0 | The share of the opacity that the particle loses at noon under a clear sky. 0 has no effect. |
| DaytimeScaleFactor | number 0.0..1.0 | NONE | 0.0 | The share of the size that the particle loses at noon under a clear sky. 0 has no effect. |
| StopsOnGround | boolean | NONE | false | If true, the particle stops when it is on the ground. |
| IgnoreCollision | boolean | NONE | false | If true, the particle goes through blocks. |
| SlidesOnGround | boolean | NONE | false | If true, the particle slides along a block that it touches. If false, the contact stops it. |
| WindScale | number 0.0..2.0 | NONE | 0.0 | How much of the wind carries the particle. 1 moves it with the air. 0 does not move it. |
| Quantity | integer 1..512 | NONE | 1 | The number of particles that the source makes at one time. |
| Spacing | number 0.0..64.0 | BLOCKS | 0.0 | The source makes a particle each time it moves this distance. 0 uses the time. |
| Lifetime | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The life of a particle. 0 uses the life of its type. |
| LifetimeVariation | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The largest random time that is added to Lifetime or taken from it. |
| MotionDuration | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which StartVelocity decreases to zero. 0 has no effect. |
| Transparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the start. 0 is the same as an absent key: the particle is opaque, but with ToTransparency it starts fully transparent. |
| ToTransparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the end. A small negative value is fully transparent. 0 is the same as an absent key: the opacity stays at Transparency. |
| OpacityFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes visible at the start. |
| OpacityFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes transparent at the end. |
| Scale | number 0.0..1024.0 | BLOCKS | 0.0 | The size of the picture. If HitboxSize is absent, the size of the type multiplies it (0.2, or 0.1 for break). |
| ToScale | number 0.0..1024.0 | BLOCKS | 0.0 | The size at the end. 0 keeps the size. |
| ScaleFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle grows at the start. |
| ScaleFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes smaller at the end. |
| HitboxSize | number 0.01..4, or 0 | BLOCKS | 0.0 | The size of the collision box. 0 uses the size of the type (0.2, or 0.1 for break). |
| Texture | string | NONE | absent | The texture of the particle. If it is absent, the texture of the type applies. |
| TextureList | list of string | NONE | [] | The textures of the particle, in order. Without FrameIntervals, the particle shows only one of them. |
| FrameIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each texture of TextureList shows. The times repeat. |
| RandomTexture | boolean | NONE | false | If true, the particle starts at a random texture of TextureList. |
| Color | RGB hex or [r,g,b] | NONE | "#ffffff" | The colour of the particle. |
| ToColor | RGB hex or [r,g,b] | NONE | absent | The colour at the end. If it is absent, the colour does not change. |
| ColorList | list of RGB hex or [r,g,b] | NONE | [] | The colours of the particle, in order. UseBlockColor replaces them. |
| ColorIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each colour of ColorList shows. The times repeat. |
| RandomColor | boolean | NONE | false | If true, the particle starts at a random colour of ColorList. |
| Position | vector [x,y,z] | BLOCKS | absent | The position from the source, in the frame of SpawningOrientation. |
| AngularSpeed | vector [x,y,z] | DEGREES_PER_SECOND | absent | The speed of the spin. A fixed picture uses all three axes, and other pictures use only z. |
| VelocityVariation | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest random speed that is added to StartVelocity or taken from it, for each axis. If it is absent, it is 0.4. |
| InheritedShare | vector [x,y,z] | NONE | absent | The share of the speed of the source that the particle gets, for each axis. If it is absent, the particle gets no speed from the source. |
| StartVelocity | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The speed at the start, in the frame of SpawningOrientation. |
| Acceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the world. |
| RelativeAcceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the movement of the particle. |
| SpeedLimit | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest speed for each axis. If it is absent, there is no limit. |
| UseBlockColor | boolean | NONE | false | If true, the particle has the map colour of the struck block or of the block below. The colour replaces Color, ToColor and ColorList. |
| GetBlockPropertiesFromGround | boolean | NONE | false | If true, the particle uses the block on the ground below its start point, for its texture and for UseBlockColor. |
| Emission | block Emission | NONE | absent | The light and the heat that the particle gives. If it is absent, it gives none. |
| Rotation | vector [x,y,z] | DEGREES | absent | The rotation at the start for each axis, if RenderingOrientation is fixed. |
| RotationVariation | vector [x,y,z] | DEGREES | absent | The largest random angle that is added to Rotation or taken from it, for each axis. |

## $[Type=diesel].Effects.Sounds: sound

A sound and how far players hear it. It has a Sample or Layers.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Loudness | number 40.0..200.0 | DECIBELS | required | How loud the source is at a distance of 1 metre. A louder sound goes farther. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| Pilot | block pilot sound | NONE | absent | What the player in the craft hears. If the key is absent, it is this sound. |
| Mix | mix: bands, engine | NONE | "bands" | How the repeated layers mix: "bands" for usual sounds, "engine" for an engine with a start and a stop. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | For "engine", how long the start takes. 0 uses the length of the start sound. For "bands", the time in which the sound becomes loud. |
| At | point [x, y, z] | PIXELS | absent | The point of the model where the sound is. If the key is absent, it is the origin of the model. |
| Doppler | number 0.0..4.0 | NONE | 1.0 | How strongly the pitch changes with the speed of the craft and the player. 0 turns this off. |
| Heat | block sound heat | NONE | absent | Changes the sound of a shot with a variable. If the key is absent, all shots sound the same. |
| Radius | number 0.0..16.0 | BLOCKS | 1.0 | The size of the source. A player in this radius hears the sound from all sides. |
| Voices | integer 1..64 | NONE | 8 | How many of this sound can play at the same time. |
| PitchSpread | number 0.0..0.5 | NONE | 0.0 | The largest random change of the pitch, as a part of the pitch. |
| Cabin | boolean | NONE | false | The sound is in the cab. A player outside hears it through the walls. |
| QuietBelow | number 0.0..1.0 | SHARE | 0.3 | For the engine of a helicopter: under this share of the full rotor speed, the sound gets quiet. 0 turns this off. |
| StallFade | number 0.05..10.0 | SECONDS | 1.0 | For the engine of a helicopter: how long the sound takes to die away when a block stops the rotor or the rotor breaks. |

## $[Type=diesel].Effects.Sounds.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=diesel].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=diesel].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=diesel].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=diesel].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=diesel].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=diesel].Effects.Sounds.Pilot: pilot sound

What the player in the craft hears.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | The time in which a repeated sound becomes loud. |

## $[Type=diesel].Effects.Sounds.Pilot.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=diesel].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=diesel].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=diesel].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=diesel].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=diesel].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=diesel].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $[Type=diesel].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $[Type=diesel].Timing: Timing

The times to start and to stop.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| StartDuration | number 0..60 | SECONDS | 0.0 | How long a start takes. The engine gives no power until it ends. 0 starts immediately. |
| StopDuration | number 0..60 | SECONDS | 0.0 | How long a stop takes. The player cannot start the engine until it ends. 0 stops immediately. |

## $[Type=turboshaft]: turboshaft engine

A gas turbine that turns a shaft, for example in a helicopter.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Drive | block Drive | NONE | required | The power, the speeds and the fuel. |
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | {} | The times to start, to stop and to change speed. |

## $[Type=turboshaft].Drive: Drive

The power, the speeds and the fuel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Power | number 0.01..1000000 | KILOWATTS | required | The power of the engine. |
| Revs | block Revs | NONE | required | The speeds of the engine. |
| Store | string | NONE | required | The id of the fuel tank in Stores. |
| IdleGas | number 0..1 | NONE | 0.6 | The power of the gas generator at idle, as a part of its full power. |
| Consumption | number 50..2000 | GRAMS_PER_KWH | 400.0 | How much fuel the engine burns for its power. |

## $[Type=turboshaft].Drive.Revs: Revs

The speeds of the engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Idle | number 0..1000000 | RPM | absent | The speed at idle. If the key is absent, it comes from the type of the engine. |
| Max | number 1..1000000 | RPM | required | The highest speed. |

## $[Type=turboshaft].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 500.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 15.0 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $[Type=turboshaft].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $[Type=turboshaft].Effects.Exhaust.Particles[]: particle

One particle that a cue, a round or a craft makes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Type | smoke, flame, bubble, break, generic, streak | NONE | "generic" | The preset of the motion and the look. generic has none, break is a piece of a block, streak is a long spark. |
| SpawningOrientation | entity, world, motion, facing | NONE | "world" | The frame of Position and StartVelocity: the world, the forward direction of the source (entity), its motion, or out of the struck surface (facing). |
| RenderingOrientation | fixed, player, yaxis, motion, decal | NONE | absent | How the picture turns: player looks at the camera, fixed uses Rotation, motion follows the movement. If it is absent, a streak uses motion and other types use player. |
| SpawnEveryTick | boolean | NONE | false | If true, the source makes particles in each tick while it operates. |
| Bright | boolean | NONE | absent | If true, the particle has full brightness in the dark. If it is absent, only a flame has it. |
| Blended | boolean | NONE | false | If true, the particle adds its colour to the background as light. |
| DaytimeReductionFactor | number 0.0..1.0 | NONE | 0.0 | The share of the opacity that the particle loses at noon under a clear sky. 0 has no effect. |
| DaytimeScaleFactor | number 0.0..1.0 | NONE | 0.0 | The share of the size that the particle loses at noon under a clear sky. 0 has no effect. |
| StopsOnGround | boolean | NONE | false | If true, the particle stops when it is on the ground. |
| IgnoreCollision | boolean | NONE | false | If true, the particle goes through blocks. |
| SlidesOnGround | boolean | NONE | false | If true, the particle slides along a block that it touches. If false, the contact stops it. |
| WindScale | number 0.0..2.0 | NONE | 0.0 | How much of the wind carries the particle. 1 moves it with the air. 0 does not move it. |
| Quantity | integer 1..512 | NONE | 1 | The number of particles that the source makes at one time. |
| Spacing | number 0.0..64.0 | BLOCKS | 0.0 | The source makes a particle each time it moves this distance. 0 uses the time. |
| Lifetime | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The life of a particle. 0 uses the life of its type. |
| LifetimeVariation | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The largest random time that is added to Lifetime or taken from it. |
| MotionDuration | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which StartVelocity decreases to zero. 0 has no effect. |
| Transparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the start. 0 is the same as an absent key: the particle is opaque, but with ToTransparency it starts fully transparent. |
| ToTransparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the end. A small negative value is fully transparent. 0 is the same as an absent key: the opacity stays at Transparency. |
| OpacityFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes visible at the start. |
| OpacityFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes transparent at the end. |
| Scale | number 0.0..1024.0 | BLOCKS | 0.0 | The size of the picture. If HitboxSize is absent, the size of the type multiplies it (0.2, or 0.1 for break). |
| ToScale | number 0.0..1024.0 | BLOCKS | 0.0 | The size at the end. 0 keeps the size. |
| ScaleFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle grows at the start. |
| ScaleFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes smaller at the end. |
| HitboxSize | number 0.01..4, or 0 | BLOCKS | 0.0 | The size of the collision box. 0 uses the size of the type (0.2, or 0.1 for break). |
| Texture | string | NONE | absent | The texture of the particle. If it is absent, the texture of the type applies. |
| TextureList | list of string | NONE | [] | The textures of the particle, in order. Without FrameIntervals, the particle shows only one of them. |
| FrameIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each texture of TextureList shows. The times repeat. |
| RandomTexture | boolean | NONE | false | If true, the particle starts at a random texture of TextureList. |
| Color | RGB hex or [r,g,b] | NONE | "#ffffff" | The colour of the particle. |
| ToColor | RGB hex or [r,g,b] | NONE | absent | The colour at the end. If it is absent, the colour does not change. |
| ColorList | list of RGB hex or [r,g,b] | NONE | [] | The colours of the particle, in order. UseBlockColor replaces them. |
| ColorIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each colour of ColorList shows. The times repeat. |
| RandomColor | boolean | NONE | false | If true, the particle starts at a random colour of ColorList. |
| Position | vector [x,y,z] | BLOCKS | absent | The position from the source, in the frame of SpawningOrientation. |
| AngularSpeed | vector [x,y,z] | DEGREES_PER_SECOND | absent | The speed of the spin. A fixed picture uses all three axes, and other pictures use only z. |
| VelocityVariation | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest random speed that is added to StartVelocity or taken from it, for each axis. If it is absent, it is 0.4. |
| InheritedShare | vector [x,y,z] | NONE | absent | The share of the speed of the source that the particle gets, for each axis. If it is absent, the particle gets no speed from the source. |
| StartVelocity | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The speed at the start, in the frame of SpawningOrientation. |
| Acceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the world. |
| RelativeAcceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the movement of the particle. |
| SpeedLimit | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest speed for each axis. If it is absent, there is no limit. |
| UseBlockColor | boolean | NONE | false | If true, the particle has the map colour of the struck block or of the block below. The colour replaces Color, ToColor and ColorList. |
| GetBlockPropertiesFromGround | boolean | NONE | false | If true, the particle uses the block on the ground below its start point, for its texture and for UseBlockColor. |
| Emission | block Emission | NONE | absent | The light and the heat that the particle gives. If it is absent, it gives none. |
| Rotation | vector [x,y,z] | DEGREES | absent | The rotation at the start for each axis, if RenderingOrientation is fixed. |
| RotationVariation | vector [x,y,z] | DEGREES | absent | The largest random angle that is added to Rotation or taken from it, for each axis. |

## $[Type=turboshaft].Effects.Sounds: sound

A sound and how far players hear it. It has a Sample or Layers.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Loudness | number 40.0..200.0 | DECIBELS | required | How loud the source is at a distance of 1 metre. A louder sound goes farther. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| Pilot | block pilot sound | NONE | absent | What the player in the craft hears. If the key is absent, it is this sound. |
| Mix | mix: bands, engine | NONE | "bands" | How the repeated layers mix: "bands" for usual sounds, "engine" for an engine with a start and a stop. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | For "engine", how long the start takes. 0 uses the length of the start sound. For "bands", the time in which the sound becomes loud. |
| At | point [x, y, z] | PIXELS | absent | The point of the model where the sound is. If the key is absent, it is the origin of the model. |
| Doppler | number 0.0..4.0 | NONE | 1.0 | How strongly the pitch changes with the speed of the craft and the player. 0 turns this off. |
| Heat | block sound heat | NONE | absent | Changes the sound of a shot with a variable. If the key is absent, all shots sound the same. |
| Radius | number 0.0..16.0 | BLOCKS | 1.0 | The size of the source. A player in this radius hears the sound from all sides. |
| Voices | integer 1..64 | NONE | 8 | How many of this sound can play at the same time. |
| PitchSpread | number 0.0..0.5 | NONE | 0.0 | The largest random change of the pitch, as a part of the pitch. |
| Cabin | boolean | NONE | false | The sound is in the cab. A player outside hears it through the walls. |
| QuietBelow | number 0.0..1.0 | SHARE | 0.3 | For the engine of a helicopter: under this share of the full rotor speed, the sound gets quiet. 0 turns this off. |
| StallFade | number 0.05..10.0 | SECONDS | 1.0 | For the engine of a helicopter: how long the sound takes to die away when a block stops the rotor or the rotor breaks. |

## $[Type=turboshaft].Effects.Sounds.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=turboshaft].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turboshaft].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turboshaft].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turboshaft].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turboshaft].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turboshaft].Effects.Sounds.Pilot: pilot sound

What the player in the craft hears.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | The time in which a repeated sound becomes loud. |

## $[Type=turboshaft].Effects.Sounds.Pilot.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=turboshaft].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turboshaft].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $[Type=turboshaft].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $[Type=turboshaft].Timing: Timing

The times to start, to stop and to change speed.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| SpoolUp | number 0.01..60 | SECONDS | 3.0 | The time to go from idle to full power. |
| SpoolDown | number 0.01..60 | SECONDS | 2.0 | The time to go from full power to idle. |
| StartDuration | number 0..60 | SECONDS | 0.0 | How long a start takes. The engine gives no power until it ends. 0 starts immediately. |
| StopDuration | number 0..60 | SECONDS | 0.0 | How long a stop takes. The player cannot start the engine until it ends. 0 stops immediately. |

## $[Type=turbojet]: turbojet engine

A jet engine. It pushes the craft without a propeller.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Thrust | number 1..10000000 | NEWTONS | required | The full thrust when the craft does not move. |
| Drive | block Drive | NONE | required | The highest speed and the fuel. |
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | {} | The times to start, to stop and to change speed. |

## $[Type=turbojet].Drive: Drive

The highest speed and the fuel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Revs | block Revs | NONE | required | The speeds of the engine. |
| Store | string | NONE | required | The id of the fuel tank in Stores. |
| IdleFraction | number 0..1 | NONE | 0.5 | The thrust and the speed at idle, as a part of the full values. |
| Consumption | number 0.1..200 | GRAMS_PER_KN_S | 25.0 | How much fuel the engine burns for its thrust. |

## $[Type=turbojet].Drive.Revs: Revs

The speeds of the engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Max | number 1..1000000 | RPM | required | The highest speed. |

## $[Type=turbojet].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 700.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 10.0 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $[Type=turbojet].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $[Type=turbojet].Effects.Exhaust.Particles[]: particle

One particle that a cue, a round or a craft makes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Type | smoke, flame, bubble, break, generic, streak | NONE | "generic" | The preset of the motion and the look. generic has none, break is a piece of a block, streak is a long spark. |
| SpawningOrientation | entity, world, motion, facing | NONE | "world" | The frame of Position and StartVelocity: the world, the forward direction of the source (entity), its motion, or out of the struck surface (facing). |
| RenderingOrientation | fixed, player, yaxis, motion, decal | NONE | absent | How the picture turns: player looks at the camera, fixed uses Rotation, motion follows the movement. If it is absent, a streak uses motion and other types use player. |
| SpawnEveryTick | boolean | NONE | false | If true, the source makes particles in each tick while it operates. |
| Bright | boolean | NONE | absent | If true, the particle has full brightness in the dark. If it is absent, only a flame has it. |
| Blended | boolean | NONE | false | If true, the particle adds its colour to the background as light. |
| DaytimeReductionFactor | number 0.0..1.0 | NONE | 0.0 | The share of the opacity that the particle loses at noon under a clear sky. 0 has no effect. |
| DaytimeScaleFactor | number 0.0..1.0 | NONE | 0.0 | The share of the size that the particle loses at noon under a clear sky. 0 has no effect. |
| StopsOnGround | boolean | NONE | false | If true, the particle stops when it is on the ground. |
| IgnoreCollision | boolean | NONE | false | If true, the particle goes through blocks. |
| SlidesOnGround | boolean | NONE | false | If true, the particle slides along a block that it touches. If false, the contact stops it. |
| WindScale | number 0.0..2.0 | NONE | 0.0 | How much of the wind carries the particle. 1 moves it with the air. 0 does not move it. |
| Quantity | integer 1..512 | NONE | 1 | The number of particles that the source makes at one time. |
| Spacing | number 0.0..64.0 | BLOCKS | 0.0 | The source makes a particle each time it moves this distance. 0 uses the time. |
| Lifetime | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The life of a particle. 0 uses the life of its type. |
| LifetimeVariation | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The largest random time that is added to Lifetime or taken from it. |
| MotionDuration | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which StartVelocity decreases to zero. 0 has no effect. |
| Transparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the start. 0 is the same as an absent key: the particle is opaque, but with ToTransparency it starts fully transparent. |
| ToTransparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the end. A small negative value is fully transparent. 0 is the same as an absent key: the opacity stays at Transparency. |
| OpacityFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes visible at the start. |
| OpacityFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes transparent at the end. |
| Scale | number 0.0..1024.0 | BLOCKS | 0.0 | The size of the picture. If HitboxSize is absent, the size of the type multiplies it (0.2, or 0.1 for break). |
| ToScale | number 0.0..1024.0 | BLOCKS | 0.0 | The size at the end. 0 keeps the size. |
| ScaleFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle grows at the start. |
| ScaleFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes smaller at the end. |
| HitboxSize | number 0.01..4, or 0 | BLOCKS | 0.0 | The size of the collision box. 0 uses the size of the type (0.2, or 0.1 for break). |
| Texture | string | NONE | absent | The texture of the particle. If it is absent, the texture of the type applies. |
| TextureList | list of string | NONE | [] | The textures of the particle, in order. Without FrameIntervals, the particle shows only one of them. |
| FrameIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each texture of TextureList shows. The times repeat. |
| RandomTexture | boolean | NONE | false | If true, the particle starts at a random texture of TextureList. |
| Color | RGB hex or [r,g,b] | NONE | "#ffffff" | The colour of the particle. |
| ToColor | RGB hex or [r,g,b] | NONE | absent | The colour at the end. If it is absent, the colour does not change. |
| ColorList | list of RGB hex or [r,g,b] | NONE | [] | The colours of the particle, in order. UseBlockColor replaces them. |
| ColorIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each colour of ColorList shows. The times repeat. |
| RandomColor | boolean | NONE | false | If true, the particle starts at a random colour of ColorList. |
| Position | vector [x,y,z] | BLOCKS | absent | The position from the source, in the frame of SpawningOrientation. |
| AngularSpeed | vector [x,y,z] | DEGREES_PER_SECOND | absent | The speed of the spin. A fixed picture uses all three axes, and other pictures use only z. |
| VelocityVariation | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest random speed that is added to StartVelocity or taken from it, for each axis. If it is absent, it is 0.4. |
| InheritedShare | vector [x,y,z] | NONE | absent | The share of the speed of the source that the particle gets, for each axis. If it is absent, the particle gets no speed from the source. |
| StartVelocity | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The speed at the start, in the frame of SpawningOrientation. |
| Acceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the world. |
| RelativeAcceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the movement of the particle. |
| SpeedLimit | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest speed for each axis. If it is absent, there is no limit. |
| UseBlockColor | boolean | NONE | false | If true, the particle has the map colour of the struck block or of the block below. The colour replaces Color, ToColor and ColorList. |
| GetBlockPropertiesFromGround | boolean | NONE | false | If true, the particle uses the block on the ground below its start point, for its texture and for UseBlockColor. |
| Emission | block Emission | NONE | absent | The light and the heat that the particle gives. If it is absent, it gives none. |
| Rotation | vector [x,y,z] | DEGREES | absent | The rotation at the start for each axis, if RenderingOrientation is fixed. |
| RotationVariation | vector [x,y,z] | DEGREES | absent | The largest random angle that is added to Rotation or taken from it, for each axis. |

## $[Type=turbojet].Effects.Sounds: sound

A sound and how far players hear it. It has a Sample or Layers.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Loudness | number 40.0..200.0 | DECIBELS | required | How loud the source is at a distance of 1 metre. A louder sound goes farther. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| Pilot | block pilot sound | NONE | absent | What the player in the craft hears. If the key is absent, it is this sound. |
| Mix | mix: bands, engine | NONE | "bands" | How the repeated layers mix: "bands" for usual sounds, "engine" for an engine with a start and a stop. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | For "engine", how long the start takes. 0 uses the length of the start sound. For "bands", the time in which the sound becomes loud. |
| At | point [x, y, z] | PIXELS | absent | The point of the model where the sound is. If the key is absent, it is the origin of the model. |
| Doppler | number 0.0..4.0 | NONE | 1.0 | How strongly the pitch changes with the speed of the craft and the player. 0 turns this off. |
| Heat | block sound heat | NONE | absent | Changes the sound of a shot with a variable. If the key is absent, all shots sound the same. |
| Radius | number 0.0..16.0 | BLOCKS | 1.0 | The size of the source. A player in this radius hears the sound from all sides. |
| Voices | integer 1..64 | NONE | 8 | How many of this sound can play at the same time. |
| PitchSpread | number 0.0..0.5 | NONE | 0.0 | The largest random change of the pitch, as a part of the pitch. |
| Cabin | boolean | NONE | false | The sound is in the cab. A player outside hears it through the walls. |
| QuietBelow | number 0.0..1.0 | SHARE | 0.3 | For the engine of a helicopter: under this share of the full rotor speed, the sound gets quiet. 0 turns this off. |
| StallFade | number 0.05..10.0 | SECONDS | 1.0 | For the engine of a helicopter: how long the sound takes to die away when a block stops the rotor or the rotor breaks. |

## $[Type=turbojet].Effects.Sounds.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=turbojet].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turbojet].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turbojet].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turbojet].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turbojet].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turbojet].Effects.Sounds.Pilot: pilot sound

What the player in the craft hears.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | The time in which a repeated sound becomes loud. |

## $[Type=turbojet].Effects.Sounds.Pilot.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=turbojet].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turbojet].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turbojet].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turbojet].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turbojet].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=turbojet].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $[Type=turbojet].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $[Type=turbojet].Timing: Timing

The times to start, to stop and to change speed.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| SpoolUp | number 0.01..60 | SECONDS | 4.0 | The time to go from idle to full power. |
| SpoolDown | number 0.01..60 | SECONDS | 2.0 | The time to go from full power to idle. |
| StartDuration | number 0..60 | SECONDS | 0.0 | How long a start takes. The engine gives no power until it ends. 0 starts immediately. |
| StopDuration | number 0..60 | SECONDS | 0.0 | How long a stop takes. The player cannot start the engine until it ends. 0 stops immediately. |

## $[Type=rocket]: rocket engine

A rocket motor. The player cannot stop it after its start.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | required | How the motor burns. |

## $[Type=rocket].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 1500.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 0.5 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $[Type=rocket].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $[Type=rocket].Effects.Exhaust.Particles[]: particle

One particle that a cue, a round or a craft makes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Type | smoke, flame, bubble, break, generic, streak | NONE | "generic" | The preset of the motion and the look. generic has none, break is a piece of a block, streak is a long spark. |
| SpawningOrientation | entity, world, motion, facing | NONE | "world" | The frame of Position and StartVelocity: the world, the forward direction of the source (entity), its motion, or out of the struck surface (facing). |
| RenderingOrientation | fixed, player, yaxis, motion, decal | NONE | absent | How the picture turns: player looks at the camera, fixed uses Rotation, motion follows the movement. If it is absent, a streak uses motion and other types use player. |
| SpawnEveryTick | boolean | NONE | false | If true, the source makes particles in each tick while it operates. |
| Bright | boolean | NONE | absent | If true, the particle has full brightness in the dark. If it is absent, only a flame has it. |
| Blended | boolean | NONE | false | If true, the particle adds its colour to the background as light. |
| DaytimeReductionFactor | number 0.0..1.0 | NONE | 0.0 | The share of the opacity that the particle loses at noon under a clear sky. 0 has no effect. |
| DaytimeScaleFactor | number 0.0..1.0 | NONE | 0.0 | The share of the size that the particle loses at noon under a clear sky. 0 has no effect. |
| StopsOnGround | boolean | NONE | false | If true, the particle stops when it is on the ground. |
| IgnoreCollision | boolean | NONE | false | If true, the particle goes through blocks. |
| SlidesOnGround | boolean | NONE | false | If true, the particle slides along a block that it touches. If false, the contact stops it. |
| WindScale | number 0.0..2.0 | NONE | 0.0 | How much of the wind carries the particle. 1 moves it with the air. 0 does not move it. |
| Quantity | integer 1..512 | NONE | 1 | The number of particles that the source makes at one time. |
| Spacing | number 0.0..64.0 | BLOCKS | 0.0 | The source makes a particle each time it moves this distance. 0 uses the time. |
| Lifetime | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The life of a particle. 0 uses the life of its type. |
| LifetimeVariation | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The largest random time that is added to Lifetime or taken from it. |
| MotionDuration | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which StartVelocity decreases to zero. 0 has no effect. |
| Transparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the start. 0 is the same as an absent key: the particle is opaque, but with ToTransparency it starts fully transparent. |
| ToTransparency | number -1.0..1.0 | NONE | 0.0 | The opacity at the end. A small negative value is fully transparent. 0 is the same as an absent key: the opacity stays at Transparency. |
| OpacityFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes visible at the start. |
| OpacityFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes transparent at the end. |
| Scale | number 0.0..1024.0 | BLOCKS | 0.0 | The size of the picture. If HitboxSize is absent, the size of the type multiplies it (0.2, or 0.1 for break). |
| ToScale | number 0.0..1024.0 | BLOCKS | 0.0 | The size at the end. 0 keeps the size. |
| ScaleFadeIn | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle grows at the start. |
| ScaleFade | number 0..600, rounded to a tick (1/20) | SECONDS | 0.0 | The time in which the particle becomes smaller at the end. |
| HitboxSize | number 0.01..4, or 0 | BLOCKS | 0.0 | The size of the collision box. 0 uses the size of the type (0.2, or 0.1 for break). |
| Texture | string | NONE | absent | The texture of the particle. If it is absent, the texture of the type applies. |
| TextureList | list of string | NONE | [] | The textures of the particle, in order. Without FrameIntervals, the particle shows only one of them. |
| FrameIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each texture of TextureList shows. The times repeat. |
| RandomTexture | boolean | NONE | false | If true, the particle starts at a random texture of TextureList. |
| Color | RGB hex or [r,g,b] | NONE | "#ffffff" | The colour of the particle. |
| ToColor | RGB hex or [r,g,b] | NONE | absent | The colour at the end. If it is absent, the colour does not change. |
| ColorList | list of RGB hex or [r,g,b] | NONE | [] | The colours of the particle, in order. UseBlockColor replaces them. |
| ColorIntervals | list of number 0.05..600, rounded to a tick (1/20) | SECONDS | [] | How long each colour of ColorList shows. The times repeat. |
| RandomColor | boolean | NONE | false | If true, the particle starts at a random colour of ColorList. |
| Position | vector [x,y,z] | BLOCKS | absent | The position from the source, in the frame of SpawningOrientation. |
| AngularSpeed | vector [x,y,z] | DEGREES_PER_SECOND | absent | The speed of the spin. A fixed picture uses all three axes, and other pictures use only z. |
| VelocityVariation | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest random speed that is added to StartVelocity or taken from it, for each axis. If it is absent, it is 0.4. |
| InheritedShare | vector [x,y,z] | NONE | absent | The share of the speed of the source that the particle gets, for each axis. If it is absent, the particle gets no speed from the source. |
| StartVelocity | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The speed at the start, in the frame of SpawningOrientation. |
| Acceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the world. |
| RelativeAcceleration | vector [x,y,z] | BLOCKS_PER_SECOND_SQUARED | absent | The acceleration in the frame of the movement of the particle. |
| SpeedLimit | vector [x,y,z] | BLOCKS_PER_SECOND | absent | The largest speed for each axis. If it is absent, there is no limit. |
| UseBlockColor | boolean | NONE | false | If true, the particle has the map colour of the struck block or of the block below. The colour replaces Color, ToColor and ColorList. |
| GetBlockPropertiesFromGround | boolean | NONE | false | If true, the particle uses the block on the ground below its start point, for its texture and for UseBlockColor. |
| Emission | block Emission | NONE | absent | The light and the heat that the particle gives. If it is absent, it gives none. |
| Rotation | vector [x,y,z] | DEGREES | absent | The rotation at the start for each axis, if RenderingOrientation is fixed. |
| RotationVariation | vector [x,y,z] | DEGREES | absent | The largest random angle that is added to Rotation or taken from it, for each axis. |

## $[Type=rocket].Effects.Sounds: sound

A sound and how far players hear it. It has a Sample or Layers.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Loudness | number 40.0..200.0 | DECIBELS | required | How loud the source is at a distance of 1 metre. A louder sound goes farther. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| Pilot | block pilot sound | NONE | absent | What the player in the craft hears. If the key is absent, it is this sound. |
| Mix | mix: bands, engine | NONE | "bands" | How the repeated layers mix: "bands" for usual sounds, "engine" for an engine with a start and a stop. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | For "engine", how long the start takes. 0 uses the length of the start sound. For "bands", the time in which the sound becomes loud. |
| At | point [x, y, z] | PIXELS | absent | The point of the model where the sound is. If the key is absent, it is the origin of the model. |
| Doppler | number 0.0..4.0 | NONE | 1.0 | How strongly the pitch changes with the speed of the craft and the player. 0 turns this off. |
| Heat | block sound heat | NONE | absent | Changes the sound of a shot with a variable. If the key is absent, all shots sound the same. |
| Radius | number 0.0..16.0 | BLOCKS | 1.0 | The size of the source. A player in this radius hears the sound from all sides. |
| Voices | integer 1..64 | NONE | 8 | How many of this sound can play at the same time. |
| PitchSpread | number 0.0..0.5 | NONE | 0.0 | The largest random change of the pitch, as a part of the pitch. |
| Cabin | boolean | NONE | false | The sound is in the cab. A player outside hears it through the walls. |
| QuietBelow | number 0.0..1.0 | SHARE | 0.3 | For the engine of a helicopter: under this share of the full rotor speed, the sound gets quiet. 0 turns this off. |
| StallFade | number 0.05..10.0 | SECONDS | 1.0 | For the engine of a helicopter: how long the sound takes to die away when a block stops the rotor or the rotor breaks. |

## $[Type=rocket].Effects.Sounds.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=rocket].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=rocket].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=rocket].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=rocket].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=rocket].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=rocket].Effects.Sounds.Pilot: pilot sound

What the player in the craft hears.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play, if the sound has only one layer. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| CrossFade | number 0.01..1.0 | NONE | 0.125 | How far one layer changes into the next, as a part of the reach. |
| Layers | list of block sound layer | NONE | [] | The layers of the sound. |
| Start | string | NONE | absent | The sound of a start. |
| Stop | string | NONE | absent | The sound of a stop. |
| GearShift | string | NONE | absent | The sound of a gear change. |
| StartDuration | number 0.0..60.0 | SECONDS | 0.0 | The time in which a repeated sound becomes loud. |

## $[Type=rocket].Effects.Sounds.Pilot.Layers[]: sound layer

One sample of a sound, and the distance, the speed and the load at which it plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sample | string | NONE | absent | The sound to play. The key is necessary if Radio is false. |
| Radio | boolean | NONE | false | Plays the music of the craft radio instead of a Sample. |
| Until | number 0.0..1.0 | NONE | 0.0 | The distance at which the next layer starts, as a part of the reach. The reach is the distance where the sound ends. |
| Volume | number 0.0..8.0 | NONE | 1.0 | Multiplies the volume. |
| Pitch | number 0.1..4.0 | NONE | 1.0 | Multiplies the pitch. |
| Variants | list of string | NONE | [] | More sounds. Each time the game plays one of these or Sample at random. |
| SpeedBand | block fade window | RPM | absent | The engine speeds at which the layer plays. If the key is absent, it plays at all speeds. |
| PitchCurve | list of [rpm, pitch] points | NONE | absent | The pitch for each engine speed, as points [rpm, pitch] with rising rpm. It replaces Pitch. |
| Load | idle, load or block fade window | NONE | absent | The engine load at which the layer plays: idle, load or a range from 0 to 1. If the key is absent, it plays at all loads. |
| Zone | block fade window | NONE | absent | The distances at which the layer plays, as parts of the reach from 0 to 1. |
| Play | play: loop, start, stop, shot | NONE | "loop" | When the layer plays: all the time, or one time at a start, at a stop or at each shot. |
| Speed | block fade window | BLOCKS_PER_SECOND | absent | The craft speeds at which the layer plays. Driven wheels and tracks give the speed, if the craft has them. If the key is absent, it plays at all speeds. |
| Curve | list of [share, volume] points | NONE | absent | The volume for each distance, as points [part of the reach, volume]. |
| Slip | block fade window | NONE | absent | The wheel slip at which the layer plays. If the key is absent, slip has no effect. |

## $[Type=rocket].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=rocket].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=rocket].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=rocket].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=rocket].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $[Type=rocket].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $[Type=rocket].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $[Type=rocket].Timing: Timing

How a rocket motor burns.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Phases | list of block Phase | NONE | required | The phases of the burn, in order. |

## $[Type=rocket].Timing.Phases[]: Phase

One phase of the burn.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Duration | number 0..3600 | SECONDS | required | How long the phase lasts. |
| Thrust | number -100000000..100000000 | NEWTONS | required | The thrust in this phase. |

## Removed keys

- $[Type=electric].Kind: use Type
- $[Type=electric].Id: use From
- $[Type=electric].Power: use Drive.Power
- $[Type=electric].Revs: use Drive.Revs
- $[Type=electric].Inertia: use Drive.Inertia
- $[Type=electric].Reversible: use Drive.Reversible
- $[Type=electric].Store: use Drive.Store
- $[Type=electric].SpeedConstant: use Drive.SpeedConstant
- $[Type=electric].Resistance: use Electric.Resistance, now in milliohms
- $[Type=electric].NoLoadCurrent: use Electric.NoLoadCurrent
- $[Type=electric].MaxCurrent: use Electric.MaxCurrent
- $[Type=electric].EscEfficiency: use Electric.ControllerEfficiency
- $[Type=electric].HeatC: use Effects.Heat
- $[Type=electric].HeatTime: use Effects.HeatTime
- $[Type=electric].Sounds: use Effects.Sounds
- $[Type=electric].Exhaust: use Effects.Exhaust
- $[Type=electric].StartTime: use Timing.StartDuration
- $[Type=electric].StopTime: use Timing.StopDuration
- $[Type=electric].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $[Type=electric].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $[Type=electric].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $[Type=electric].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $[Type=electric].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $[Type=electric].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=electric].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=electric].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $[Type=electric].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=electric].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=electric].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $[Type=electric].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $[Type=electric].Effects.Exhaust.Particles[].Distance: use Spacing
- $[Type=electric].Effects.Exhaust.Particles[].IsBright: use Bright
- $[Type=electric].Effects.Exhaust.Particles[].IsBlended: use Blended
- $[Type=electric].Effects.Exhaust.Particles[].Pos: use Position
- $[Type=electric].Effects.Exhaust.Particles[].Rot: use Rotation
- $[Type=electric].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $[Type=electric].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $[Type=electric].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $[Type=electric].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $[Type=electric].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $[Type=electric].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $[Type=electric].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $[Type=electric].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $[Type=electric].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $[Type=electric].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $[Type=electric].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $[Type=electric].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $[Type=electric].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $[Type=electric].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $[Type=electric].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $[Type=electric].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=electric].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=electric].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=electric].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=electric].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=electric].Effects.Sounds.SoundId: use Sample
- $[Type=electric].Effects.Sounds.Mode: use Mix
- $[Type=electric].Effects.Sounds.StartTime: use StartDuration
- $[Type=electric].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $[Type=electric].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=electric].Effects.Sounds.Layers[].SoundId: use Sample
- $[Type=electric].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $[Type=electric].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=electric].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=electric].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=electric].Effects.Sounds.Pilot.SoundId: use Sample
- $[Type=electric].Effects.Sounds.Pilot.StartTime: use StartDuration
- $[Type=electric].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $[Type=electric].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=electric].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $[Type=electric].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=electric].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=electric].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=electric].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $[Type=electric].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $[Type=electric].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=electric].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=electric].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=electric].Effects.Sounds.Heat.GainDb: use Gain
- $[Type=electric].Effects.Sounds.Heat.BrightDb: use Brightness
- $[Type=electric].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $[Type=electric].Effects.Sounds.Heat.Level.From: use Start
- $[Type=electric].Effects.Sounds.Heat.Level.To: use End
- $[Type=piston].Kind: use Type
- $[Type=piston].Id: use From
- $[Type=piston].Power: use Drive.Power
- $[Type=piston].Revs: use Drive.Revs
- $[Type=piston].Inertia: use Drive.Inertia
- $[Type=piston].Store: use Drive.Store
- $[Type=piston].Consumption: use Drive.Consumption
- $[Type=piston].Friction: use Drive.Friction
- $[Type=piston].HeatC: use Effects.Heat
- $[Type=piston].HeatTime: use Effects.HeatTime
- $[Type=piston].Sounds: use Effects.Sounds
- $[Type=piston].Exhaust: use Effects.Exhaust
- $[Type=piston].StartTime: use Timing.StartDuration
- $[Type=piston].StopTime: use Timing.StopDuration
- $[Type=piston].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $[Type=piston].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $[Type=piston].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $[Type=piston].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $[Type=piston].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $[Type=piston].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=piston].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=piston].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $[Type=piston].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=piston].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=piston].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $[Type=piston].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $[Type=piston].Effects.Exhaust.Particles[].Distance: use Spacing
- $[Type=piston].Effects.Exhaust.Particles[].IsBright: use Bright
- $[Type=piston].Effects.Exhaust.Particles[].IsBlended: use Blended
- $[Type=piston].Effects.Exhaust.Particles[].Pos: use Position
- $[Type=piston].Effects.Exhaust.Particles[].Rot: use Rotation
- $[Type=piston].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $[Type=piston].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $[Type=piston].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $[Type=piston].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $[Type=piston].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $[Type=piston].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $[Type=piston].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $[Type=piston].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $[Type=piston].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $[Type=piston].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $[Type=piston].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $[Type=piston].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $[Type=piston].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $[Type=piston].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $[Type=piston].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $[Type=piston].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=piston].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=piston].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=piston].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=piston].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=piston].Effects.Sounds.SoundId: use Sample
- $[Type=piston].Effects.Sounds.Mode: use Mix
- $[Type=piston].Effects.Sounds.StartTime: use StartDuration
- $[Type=piston].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $[Type=piston].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=piston].Effects.Sounds.Layers[].SoundId: use Sample
- $[Type=piston].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $[Type=piston].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=piston].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=piston].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=piston].Effects.Sounds.Pilot.SoundId: use Sample
- $[Type=piston].Effects.Sounds.Pilot.StartTime: use StartDuration
- $[Type=piston].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $[Type=piston].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=piston].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $[Type=piston].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=piston].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=piston].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=piston].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $[Type=piston].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $[Type=piston].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=piston].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=piston].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=piston].Effects.Sounds.Heat.GainDb: use Gain
- $[Type=piston].Effects.Sounds.Heat.BrightDb: use Brightness
- $[Type=piston].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $[Type=piston].Effects.Sounds.Heat.Level.From: use Start
- $[Type=piston].Effects.Sounds.Heat.Level.To: use End
- $[Type=diesel].Kind: use Type
- $[Type=diesel].Id: use From
- $[Type=diesel].Power: use Drive.Power
- $[Type=diesel].Revs: use Drive.Revs
- $[Type=diesel].Inertia: use Drive.Inertia
- $[Type=diesel].Store: use Drive.Store
- $[Type=diesel].Consumption: use Drive.Consumption
- $[Type=diesel].Friction: use Drive.Friction
- $[Type=diesel].HeatC: use Effects.Heat
- $[Type=diesel].HeatTime: use Effects.HeatTime
- $[Type=diesel].Sounds: use Effects.Sounds
- $[Type=diesel].Exhaust: use Effects.Exhaust
- $[Type=diesel].StartTime: use Timing.StartDuration
- $[Type=diesel].StopTime: use Timing.StopDuration
- $[Type=diesel].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $[Type=diesel].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $[Type=diesel].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $[Type=diesel].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $[Type=diesel].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $[Type=diesel].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=diesel].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=diesel].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $[Type=diesel].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=diesel].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=diesel].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $[Type=diesel].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $[Type=diesel].Effects.Exhaust.Particles[].Distance: use Spacing
- $[Type=diesel].Effects.Exhaust.Particles[].IsBright: use Bright
- $[Type=diesel].Effects.Exhaust.Particles[].IsBlended: use Blended
- $[Type=diesel].Effects.Exhaust.Particles[].Pos: use Position
- $[Type=diesel].Effects.Exhaust.Particles[].Rot: use Rotation
- $[Type=diesel].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $[Type=diesel].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $[Type=diesel].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $[Type=diesel].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $[Type=diesel].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $[Type=diesel].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $[Type=diesel].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $[Type=diesel].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $[Type=diesel].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $[Type=diesel].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $[Type=diesel].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $[Type=diesel].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $[Type=diesel].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $[Type=diesel].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $[Type=diesel].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $[Type=diesel].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=diesel].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=diesel].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=diesel].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=diesel].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=diesel].Effects.Sounds.SoundId: use Sample
- $[Type=diesel].Effects.Sounds.Mode: use Mix
- $[Type=diesel].Effects.Sounds.StartTime: use StartDuration
- $[Type=diesel].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $[Type=diesel].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=diesel].Effects.Sounds.Layers[].SoundId: use Sample
- $[Type=diesel].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $[Type=diesel].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=diesel].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=diesel].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=diesel].Effects.Sounds.Pilot.SoundId: use Sample
- $[Type=diesel].Effects.Sounds.Pilot.StartTime: use StartDuration
- $[Type=diesel].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $[Type=diesel].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=diesel].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $[Type=diesel].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=diesel].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=diesel].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=diesel].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $[Type=diesel].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $[Type=diesel].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=diesel].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=diesel].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=diesel].Effects.Sounds.Heat.GainDb: use Gain
- $[Type=diesel].Effects.Sounds.Heat.BrightDb: use Brightness
- $[Type=diesel].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $[Type=diesel].Effects.Sounds.Heat.Level.From: use Start
- $[Type=diesel].Effects.Sounds.Heat.Level.To: use End
- $[Type=turboshaft].Kind: use Type
- $[Type=turboshaft].Id: use From
- $[Type=turboshaft].Power: use Drive.Power
- $[Type=turboshaft].Revs: use Drive.Revs
- $[Type=turboshaft].Store: use Drive.Store
- $[Type=turboshaft].IdleGas: use Drive.IdleGas
- $[Type=turboshaft].Consumption: use Drive.Consumption
- $[Type=turboshaft].HeatC: use Effects.Heat
- $[Type=turboshaft].HeatTime: use Effects.HeatTime
- $[Type=turboshaft].Sounds: use Effects.Sounds
- $[Type=turboshaft].Exhaust: use Effects.Exhaust
- $[Type=turboshaft].SpoolUp: use Timing.SpoolUp
- $[Type=turboshaft].SpoolDown: use Timing.SpoolDown
- $[Type=turboshaft].StartTime: use Timing.StartDuration
- $[Type=turboshaft].StopTime: use Timing.StopDuration
- $[Type=turboshaft].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $[Type=turboshaft].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].Distance: use Spacing
- $[Type=turboshaft].Effects.Exhaust.Particles[].IsBright: use Bright
- $[Type=turboshaft].Effects.Exhaust.Particles[].IsBlended: use Blended
- $[Type=turboshaft].Effects.Exhaust.Particles[].Pos: use Position
- $[Type=turboshaft].Effects.Exhaust.Particles[].Rot: use Rotation
- $[Type=turboshaft].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $[Type=turboshaft].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $[Type=turboshaft].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $[Type=turboshaft].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $[Type=turboshaft].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $[Type=turboshaft].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $[Type=turboshaft].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $[Type=turboshaft].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $[Type=turboshaft].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $[Type=turboshaft].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $[Type=turboshaft].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $[Type=turboshaft].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $[Type=turboshaft].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $[Type=turboshaft].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $[Type=turboshaft].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=turboshaft].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=turboshaft].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=turboshaft].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=turboshaft].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=turboshaft].Effects.Sounds.SoundId: use Sample
- $[Type=turboshaft].Effects.Sounds.Mode: use Mix
- $[Type=turboshaft].Effects.Sounds.StartTime: use StartDuration
- $[Type=turboshaft].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $[Type=turboshaft].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=turboshaft].Effects.Sounds.Layers[].SoundId: use Sample
- $[Type=turboshaft].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $[Type=turboshaft].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=turboshaft].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=turboshaft].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=turboshaft].Effects.Sounds.Pilot.SoundId: use Sample
- $[Type=turboshaft].Effects.Sounds.Pilot.StartTime: use StartDuration
- $[Type=turboshaft].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $[Type=turboshaft].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=turboshaft].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $[Type=turboshaft].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=turboshaft].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=turboshaft].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=turboshaft].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=turboshaft].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=turboshaft].Effects.Sounds.Heat.GainDb: use Gain
- $[Type=turboshaft].Effects.Sounds.Heat.BrightDb: use Brightness
- $[Type=turboshaft].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $[Type=turboshaft].Effects.Sounds.Heat.Level.From: use Start
- $[Type=turboshaft].Effects.Sounds.Heat.Level.To: use End
- $[Type=turbojet].Kind: use Type
- $[Type=turbojet].Id: use From
- $[Type=turbojet].Revs: use Drive.Revs
- $[Type=turbojet].Store: use Drive.Store
- $[Type=turbojet].IdleFraction: use Drive.IdleFraction
- $[Type=turbojet].Consumption: use Drive.Consumption
- $[Type=turbojet].HeatC: use Effects.Heat
- $[Type=turbojet].HeatTime: use Effects.HeatTime
- $[Type=turbojet].Sounds: use Effects.Sounds
- $[Type=turbojet].Exhaust: use Effects.Exhaust
- $[Type=turbojet].SpoolUp: use Timing.SpoolUp
- $[Type=turbojet].SpoolDown: use Timing.SpoolDown
- $[Type=turbojet].StartTime: use Timing.StartDuration
- $[Type=turbojet].StopTime: use Timing.StopDuration
- $[Type=turbojet].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $[Type=turbojet].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].Distance: use Spacing
- $[Type=turbojet].Effects.Exhaust.Particles[].IsBright: use Bright
- $[Type=turbojet].Effects.Exhaust.Particles[].IsBlended: use Blended
- $[Type=turbojet].Effects.Exhaust.Particles[].Pos: use Position
- $[Type=turbojet].Effects.Exhaust.Particles[].Rot: use Rotation
- $[Type=turbojet].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $[Type=turbojet].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $[Type=turbojet].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $[Type=turbojet].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $[Type=turbojet].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $[Type=turbojet].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $[Type=turbojet].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $[Type=turbojet].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $[Type=turbojet].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $[Type=turbojet].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $[Type=turbojet].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $[Type=turbojet].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $[Type=turbojet].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $[Type=turbojet].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $[Type=turbojet].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=turbojet].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=turbojet].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=turbojet].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=turbojet].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=turbojet].Effects.Sounds.SoundId: use Sample
- $[Type=turbojet].Effects.Sounds.Mode: use Mix
- $[Type=turbojet].Effects.Sounds.StartTime: use StartDuration
- $[Type=turbojet].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $[Type=turbojet].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=turbojet].Effects.Sounds.Layers[].SoundId: use Sample
- $[Type=turbojet].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $[Type=turbojet].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=turbojet].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=turbojet].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=turbojet].Effects.Sounds.Pilot.SoundId: use Sample
- $[Type=turbojet].Effects.Sounds.Pilot.StartTime: use StartDuration
- $[Type=turbojet].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $[Type=turbojet].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=turbojet].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $[Type=turbojet].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=turbojet].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=turbojet].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=turbojet].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $[Type=turbojet].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $[Type=turbojet].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=turbojet].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=turbojet].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=turbojet].Effects.Sounds.Heat.GainDb: use Gain
- $[Type=turbojet].Effects.Sounds.Heat.BrightDb: use Brightness
- $[Type=turbojet].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $[Type=turbojet].Effects.Sounds.Heat.Level.From: use Start
- $[Type=turbojet].Effects.Sounds.Heat.Level.To: use End
- $[Type=rocket].Kind: use Type
- $[Type=rocket].Id: use From
- $[Type=rocket].HeatC: use Effects.Heat
- $[Type=rocket].HeatTime: use Effects.HeatTime
- $[Type=rocket].Sounds: use Effects.Sounds
- $[Type=rocket].Exhaust: use Effects.Exhaust
- $[Type=rocket].Phases: use Timing.Phases
- $[Type=rocket].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $[Type=rocket].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $[Type=rocket].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $[Type=rocket].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $[Type=rocket].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $[Type=rocket].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=rocket].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $[Type=rocket].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $[Type=rocket].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=rocket].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $[Type=rocket].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $[Type=rocket].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $[Type=rocket].Effects.Exhaust.Particles[].Distance: use Spacing
- $[Type=rocket].Effects.Exhaust.Particles[].IsBright: use Bright
- $[Type=rocket].Effects.Exhaust.Particles[].IsBlended: use Blended
- $[Type=rocket].Effects.Exhaust.Particles[].Pos: use Position
- $[Type=rocket].Effects.Exhaust.Particles[].Rot: use Rotation
- $[Type=rocket].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $[Type=rocket].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $[Type=rocket].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $[Type=rocket].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $[Type=rocket].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $[Type=rocket].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $[Type=rocket].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $[Type=rocket].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $[Type=rocket].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $[Type=rocket].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $[Type=rocket].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $[Type=rocket].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $[Type=rocket].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $[Type=rocket].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $[Type=rocket].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $[Type=rocket].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=rocket].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=rocket].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=rocket].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=rocket].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $[Type=rocket].Effects.Sounds.SoundId: use Sample
- $[Type=rocket].Effects.Sounds.Mode: use Mix
- $[Type=rocket].Effects.Sounds.StartTime: use StartDuration
- $[Type=rocket].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $[Type=rocket].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=rocket].Effects.Sounds.Layers[].SoundId: use Sample
- $[Type=rocket].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $[Type=rocket].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=rocket].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=rocket].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=rocket].Effects.Sounds.Pilot.SoundId: use Sample
- $[Type=rocket].Effects.Sounds.Pilot.StartTime: use StartDuration
- $[Type=rocket].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $[Type=rocket].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $[Type=rocket].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $[Type=rocket].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=rocket].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=rocket].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $[Type=rocket].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $[Type=rocket].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $[Type=rocket].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $[Type=rocket].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $[Type=rocket].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $[Type=rocket].Effects.Sounds.Heat.GainDb: use Gain
- $[Type=rocket].Effects.Sounds.Heat.BrightDb: use Brightness
- $[Type=rocket].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $[Type=rocket].Effects.Sounds.Heat.Level.From: use Start
- $[Type=rocket].Effects.Sounds.Heat.Level.To: use End
- $[Type=rocket].Timing.Phases[].Time: use Duration
