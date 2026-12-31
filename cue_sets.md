# cue_sets

## $: Cue set

The cues of a set for a craft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Cues | list of block Cue | NONE | required | The cues, in order. |

## $.Cues[]: Cue

What plays, and when.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| On | non-empty string | NONE | absent | The event that plays the cue. |
| When | condition block | NONE | absent | With On, a filter for the values of the event. Without On, the cue plays each time this condition becomes true. |
| While | condition block | NONE | absent | The cue holds while this condition is true. |
| Bone | model bone or a list of them | NONE | absent | The bones where the cue plays. If the key is absent, it plays at the usual point of the object. |
| At | wheels, belts, bones or ground | NONE | absent | Checks the condition at each place of this type, for example each wheel. Use it only with When or While. |
| Surface | boolean | NONE | false | The particles start at the surface of the water above or below the place. |
| Particles | list of block particle | NONE | absent | The particles of the cue. |
| Sound | sound profile block | NONE | absent | The sound of the cue. |
| Shake | shake preset id or block shake or a list of them | NONE | absent | The shakes of the camera. |
| Glare | block Glare | NONE | absent | Makes the thermal picture dark for one frame. |
| Light | block Light | NONE | absent | A lamp. Use it only with While, on a craft, an object or a hand gun. |
| Emissive | block Emissive | NONE | absent | A glow of the bones. Use it only with While, on a craft, an object or a hand gun. |
| Gain | block Gain | NONE | absent | A variable that changes the strength of the lamp, the glow, the sound or the shot. |
| Heat | block Heat | NONE | absent | Colours the glow by its temperature. It needs a Light or an Emissive. |
| Trail | block Trail | NONE | absent | A line that each bone leaves in the air. Use it only with While, on a craft or an object. |
| Clip | clip reference or block Clip | NONE | absent | The animation that the model plays. |
| Jolt | list of block Jolt | NONE | [] | Kicks to parts that swing. Use it only with On or When. |
| Impulse | block Impulse | NONE | absent | A short push that moves bones. Use it only with On or When. |
| Throw | block Throw | NONE | absent | A part that flies away. Use it only with On or When. |
| Delay | number | SECONDS | absent | The delay before the particles and Throw, up to 5. Use it only with On or When. |
| From | non-empty string | NONE | absent | The library cue to start from, a file in data/<pack>/cues/. |
| Set | block Set | NONE | absent | Puts a craft cue set in the place of this row. The row must have no other key. |

## $.Cues[].Particles[]: particle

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

## $.Cues[].Sound: sound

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

## $.Cues[].Sound.Layers[]: sound layer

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

## $.Cues[].Sound.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Cues[].Sound.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Cues[].Sound.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Cues[].Sound.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Cues[].Sound.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Cues[].Sound.Pilot: pilot sound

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

## $.Cues[].Sound.Pilot.Layers[]: sound layer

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

## $.Cues[].Sound.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Cues[].Sound.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Cues[].Sound.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Cues[].Sound.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Cues[].Sound.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Cues[].Sound.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Cues[].Sound.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Cues[].Shake[]: shake

How the camera shakes. An absent key has the value of the From preset.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | non-empty string | NONE | absent | The shake preset to start from. If the key is absent, it is the base shake. |
| Scale | number | NONE | absent | Multiplies the full shake. |
| Away | boolean | NONE | absent | The kick pushes the camera away from its source. |
| Blur | number, shake preset id or block shake blur | NONE | absent | The blur of the screen during the shake. |
| Hands | number | NONE | absent | The part of the shake that a gun in the hands takes, from 0 to 1. |
| Movement | block shake movement | NONE | absent | How far, how fast and how long the camera moves. |
| Falloff | block shake falloff | NONE | absent | How the shake becomes weak with the distance and with the sound. |

## $.Cues[].Shake[].Blur: shake blur

The blur of the screen during a shake.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Strength | number | PIXELS | absent | The strength of the blur. |
| Sharp | number | NONE | absent | The part of the screen that stays sharp. |
| Full | number | NONE | absent | The part of the screen where the blur is full. It must be larger than Sharp. |

## $.Cues[].Shake[].Movement: shake movement

How far, how fast and how long a shake moves the camera.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Pitch | number | DEGREES | absent | The largest pitch of the camera. |
| Yaw | number | DEGREES | absent | The largest yaw of the camera. |
| Roll | number | DEGREES | absent | The largest roll of the camera. |
| Frequency | number | PER_SECOND | absent | How often the camera moves to and fro. 0 gives one slow movement. |
| Hold | number | SECONDS | absent | The time at full strength. |
| Decay | number | SECONDS | absent | How slowly the shake becomes weak after Hold. |
| Damping | number | NONE | absent | The damping ratio of a kick, from 0 to 1. 0 gives a shake and not a kick. |
| Random | boolean | NONE | absent | Each shake has a random direction and strength on each axis. |

## $.Cues[].Shake[].Falloff: shake falloff

How a shake becomes weak with the distance and with the sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Exponent | number | NONE | absent | How the shake becomes weak up to Radius. 1 is even. A higher value makes it weak sooner. |
| Inside | number | NONE | absent | Multiplies the shake for the player who controls the craft or sits in it. |
| Loudness | number | DECIBELS | absent | The level of the sound at which the shake has the strength of Scale. 0 ignores the sound. |
| Radius | number | BLOCKS | absent | The distance at which the shake ends. 0 shakes only the player who controls the craft. |
| Reach | number | NONE | absent | The part of the sound distance that replaces Radius, from 0 to 1. 0 uses Radius. |

## $.Cues[].Glare: Glare

Makes the thermal picture dark for one frame.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Dim | number | NONE | required | How dark the picture is, above 0 and up to 1. 1 is black. |

## $.Cues[].Light: Light

A lamp at the bones of the cue. It is on while the cue holds.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Color | RGB hex or [r,g,b] | NONE | absent | The colour of the light. If the key is absent, it is white. |
| Intensity | number 0 or more | NONE | 1.0 | Multiplies the brightness. |
| Radius | number 0 or more | BLOCKS | absent | How far the light goes. If the key is absent, it is 8 blocks, or Range of the laser. |
| CloudRadius | number 0 or more | BLOCKS | 0.0 | How far the light goes to the clouds. |
| Cone | block Cone | NONE | absent | Makes the lamp a spot light. If the key is absent, the lamp lights in all directions. |
| Offset | vector [x,y,z] | PIXELS | absent | Moves the lamp from the bone. |
| Angles | vector [x,y,z] | DEGREES | [0.0,0.0,0.0] | The pitch, yaw and roll of the lamp. |
| Onto | world, model or riders or a list of them | NONE | "world" | What the lamp lights. |
| Flare | number 0 or more | BLOCKS | absent | The size of the glare around the lamp. If the key is absent, it follows the brightness. 0 turns it off. |
| Beam | number 0 or more | NONE | absent | How strongly the beam shows in the air. If the key is absent, a cone has 1 and a lamp without a cone has no beam. |
| Room | list of vector [x,y,z] | PIXELS | absent | Two corners of a box that the light fills equally, measured from the bone. Do not use it with Cone. |
| Shape | "Bone" or block Shape | NONE | absent | The form of the lamp. "Bone" uses the cubes of the bone. Do not use it with Cone or Room. |
| Pattern | non-empty string | NONE | absent | A pattern: round, rectangle, low_beam or a texture (namespace:path.png). It needs a Cone or a Rect. |
| Profile | block Profile | NONE | absent | How the brightness changes with the distance and with the angle. |
| Clearance | number 0 or more | BLOCKS | 0.35 | A body nearer to the lamp than this makes no shadow. |
| Band | block Band | NONE | absent | How much of the light the eye and night vision see. If the key is absent, the light is usual light. |
| Laser | block Laser | NONE | absent | Makes the lamp a laser. Do not use it with Cone, Shape, Pattern, Room or Radius. |

## $.Cues[].Light.Cone: Cone

The cone of a spot light.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number above 0 up to 180 | DEGREES | required | The full angle of the cone. |
| Soft | number 0.0..1.0 | NONE | 0.25 | The part of the cone that becomes dark to its edge. |

## $.Cues[].Light.Shape: Shape

The form of a light. Write only one of the keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Line | block Line | NONE | absent | The light is a line. |
| Rect | block Rect | NONE | absent | The light is a rectangle. |
| Solid | block Solid | NONE | absent | The light is a box. |

## $.Cues[].Light.Shape.Line: Line

A line that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Length | number | PIXELS | required | The length of the line. |
| Width | number | PIXELS | required | The width of the line. |

## $.Cues[].Light.Shape.Rect: Rect

A rectangle that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the rectangle. |
| Height | number | PIXELS | required | The height of the rectangle. |

## $.Cues[].Light.Shape.Solid: Solid

A box that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the box. |
| Height | number | PIXELS | required | The height of the box. |
| Depth | number | PIXELS | required | The depth of the box. |

## $.Cues[].Light.Profile: Profile

How the brightness changes with the distance and with the angle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Distance | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the lamp to Radius. |
| Angle | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the centre of the cone to its edge. |

## $.Cues[].Light.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Cues[].Light.Laser: Laser

A laser that shows where the gun points.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Divergence | number | DEGREES | required | The full angle at which the beam becomes wider. |
| Range | number | BLOCKS | required | The largest distance of the laser. |
| Zero | number above 0 | BLOCKS | absent | The distance at which the laser crosses the line of the barrel. If the key is absent, the laser goes along its bone. |
| MinSize | number | PIXELS | 0.0 | The smallest width of the spot and the beam on the screen. |
| DotSize | number above 0 | PIXELS | absent | The smallest width of the light spot on the screen. If the key is absent, the engine sets it. |
| Line | block Line | NONE | absent | The line of the laser in the air. If the key is absent, only the usual beam shows. |
| Glare | number above 0 | DEGREES | absent | The angle from the axis in which a viewer sees the glare of the laser. If the key is absent, the engine sets it. |
| Soft | number 0.0..1.0 | NONE | 0.0 | How soft the edge of the spot is. 0 gives an equal disc. |
| Dot | block Dot | NONE | absent | The bright dot at the end of the laser. If the key is absent, there is no dot. |
| Seek | number | BLOCKS | 0.0 | How far before and after the end of the laser the dot looks for a surface. |
| EndMargin | number | BLOCKS | 0.0 | How far after the end of the laser the lamp still lights a surface. |

## $.Cues[].Light.Laser.Line: Line

The line of a laser in the air.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Core | number above 0 | BLOCKS | required | The width of the bright core. |
| Halo | number | BLOCKS | absent | The width of the soft edge. It must not be less than Core. If the key is absent, it is equal to Core. |
| HaloShare | number 0.0..1.0 | NONE | 0.0 | The brightness of the soft edge. |
| Dust | number 0.0..1.0 | NONE | 0.0 | How strongly dust in the air glitters in the line. |
| DustSize | number above 0 | BLOCKS | 1.0 | The size of the dust grains. |
| DustSpeed | number 0 or more | BLOCKS_PER_SECOND | 0.0 | How fast the dust moves. |
| Forward | number -0.9..0.9 | NONE | 0.0 | How much brighter the line is when it points to the viewer. A negative value makes it brighter from behind. |
| White | number 0.0..1.0 | NONE | 0.0 | How much a very bright core turns white. |
| Fade | number 0 or more | BLOCKS | 0.0 | The distance in which the line becomes much weaker. 0 keeps it equal. |

## $.Cues[].Light.Laser.Dot: Dot

The bright dot at the end of a laser.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| CoreSize | number above 0 | PIXELS | required | The width of the core on the screen. |
| GlowSize | number | PIXELS | absent | The width of the glow on the screen. It must not be less than CoreSize. If the key is absent, it is equal to CoreSize. |
| GlowShare | number 0.0..1.0 | NONE | 0.0 | The brightness of the glow. |
| White | number 0.0..1.0 | NONE | 0.0 | How much a very bright core turns white. |
| Rings | number 0.0..1.0 | NONE | 0.0 | The brightness of the rings around the dot. |
| RingSize | number above 0 | PIXELS | 4.0 | The distance between the rings. |
| RingReach | number above 0 | NONE | absent | How far the rings go, as a multiple of the glow. If the key is absent, the engine sets it. |

## $.Cues[].Emissive: Emissive

How the bones of the cue glow.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| On | number 0.0..1.0 | NONE | 1.0 | The brightness of the glow while the cue holds. |
| Off | number 0.0..1.0 | NONE | 0.0 | The brightness of the glow while the cue does not hold. |
| Texture | non-empty string | NONE | absent | The texture of the glow. If the key is absent, it is the texture of the model with _e at the end of its name. |
| Spread | block Spread | NONE | absent | How the glow becomes weak along the bones. If the key is absent, all of it has the same brightness. |
| Band | block Band | NONE | absent | How much of the glow the eye and night vision see. |

## $.Cues[].Emissive.Spread: Spread

How the glow becomes weak along the bones.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Origin | model bone | NONE | absent | The bone where the glow is brightest. If the key is absent, it is the centre of the bones. |
| Falloff | number 0.0..1.0 | NONE | 0.38 | The part of the glow that is lost at the distance Reach. |
| Reach | number above 0 | PIXELS | absent | The distance for Falloff. If the key is absent, it is the farthest point of the bones. |

## $.Cues[].Emissive.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Cues[].Gain: Gain

A variable that changes the strength of a lamp, a glow or a sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Lag | number | SECONDS | 0.0 | The time in which the strength follows the variable. 0 follows it immediately. |
| Start | number | NONE | 0.0 | The value of the variable at which the strength is 0. |
| End | number | NONE | 1.0 | The value of the variable at which the strength is 1. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Cues[].Heat: Heat

Colours the glow by its temperature.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Temperature | number | CELSIUS | 500.0 | The temperature at full strength. |

## $.Cues[].Trail: Trail

The line that each bone leaves in the air while the cue holds.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | 1.0 | The width of the line, from 0.1 to 16. |
| Color | RGB hex or [r,g,b] | NONE | "#ffffff" | The colour of the line. |
| Alpha | number | NONE | 0.85 | How solid the line is, from 0 to 1. 0 is invisible. |
| Lifetime | number or [min, max] | SECONDS | [4.0,5.0] | How long each point of the line stays, from 0.1 to 60. A pair [min, max] gives a random time. |
| FadeFrom | number | NONE | 0.3 | The part of its life after which a point starts to fade, from 0 to 1. |
| FadeInDistance | number | BLOCKS | 0.0 | The length in which the line appears behind the bone, from 0 to 64. |
| Spacing | number | BLOCKS | 1.0 | The distance between two points of the line, from 0.05 to 16. |

## $.Cues[].Clip: Clip

A Blockbench animation that the model plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The animation, written as <namespace>:<path>#<animation>. |
| SpeedScale | number | NONE | 1.0 | Multiplies the speed of the clip. It must be more than 0. |
| Layer | integer | NONE | 0 | If two clips move the same bone, the clip with the higher layer moves it. |
| Stops | list of string | NONE | [] | The clips that stop when this clip starts. |
| Additive | boolean | NONE | false | Adds the movement of the clip to the pose. If it is false, the clip replaces the pose. |
| Fit | mount id | NONE | absent | A mount id. The clip becomes as long as the reload of this mount. |
| In | number | SECONDS | 0.0 | The time in which the clip goes in from the pose before it. Only a clip that is not Additive uses it. |
| Out | number | SECONDS | 0.0 | The time in which the clip goes out when its cue stops it. 0 stops it immediately. |
| Shows | map of string | NONE | {} | The options that the slots show while the clip plays. The map gives the slot id and the option id. |
| Sounds | boolean | NONE | false | Plays the sound effects that are in the animation. |
| Busy | boolean | NONE | false | The player cannot fire, reload, aim or open the menu while the clip plays. |
| Skip | list of string | NONE | [] | The bones that the clip does not move. |
| Seat | seat id | NONE | absent | A seat id. The clip also moves the player in this seat. |
| Holds | list of block Hold | NONE | [] | What the limbs hold during the clip, in the order of At. |
| Marks | map of number | SECONDS | {} | Named moments of the clip. At each moment the event "mark" starts. |

## $.Cues[].Clip.Holds[]: Hold

What the limbs hold from one moment of the clip.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| At | number | SECONDS | required | The moment in the clip. |
| Duration | number | SECONDS | absent | The time to go to the hold. If the key is absent, it is the time of the parts menu or of the seat. |
| left_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| left_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |

## $.Cues[].Clip.Holds[].left_arm: limb hold

Where one limb holds a bone.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | "" | The bone that the limb holds. |
| Offset | vector [x,y,z] | PIXELS | [0.0,0.0,0.0] | Moves the hold point from the bone. |
| Rotation | vector [x,y,z] | DEGREES | [0.0,0.0,0.0] | Turns the hand on the bone. Only the arms of a held gun use it. |
| Depth | number | PIXELS | absent | How far the hand or the foot goes past the point. If the key is absent, the limb has its own value. |
| Slide | number | PIXELS | absent | How far the shoulder or the hip can move to reach the point. If the key is absent, the limb has its own value. |
| PalmShare | number | NONE | absent | How far the palm turns to its target: the centre of the wheel or PalmAt. Only an arm uses it. |
| Palm | number | DEGREES | absent | Turns the palm after PalmShare. Only an arm uses it. |
| PalmAt | vector [x,y,z] | PIXELS | absent | The point that the palm looks at. If the key is absent, it is the centre of the wheel. Only an arm uses it. |

## $.Cues[].Clip.Holds[].right_arm: limb hold

Where one limb holds a bone.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | "" | The bone that the limb holds. |
| Offset | vector [x,y,z] | PIXELS | [0.0,0.0,0.0] | Moves the hold point from the bone. |
| Rotation | vector [x,y,z] | DEGREES | [0.0,0.0,0.0] | Turns the hand on the bone. Only the arms of a held gun use it. |
| Depth | number | PIXELS | absent | How far the hand or the foot goes past the point. If the key is absent, the limb has its own value. |
| Slide | number | PIXELS | absent | How far the shoulder or the hip can move to reach the point. If the key is absent, the limb has its own value. |
| PalmShare | number | NONE | absent | How far the palm turns to its target: the centre of the wheel or PalmAt. Only an arm uses it. |
| Palm | number | DEGREES | absent | Turns the palm after PalmShare. Only an arm uses it. |
| PalmAt | vector [x,y,z] | PIXELS | absent | The point that the palm looks at. If the key is absent, it is the centre of the wheel. Only an arm uses it. |

## $.Cues[].Clip.Holds[].left_leg: limb hold

Where one limb holds a bone.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | "" | The bone that the limb holds. |
| Offset | vector [x,y,z] | PIXELS | [0.0,0.0,0.0] | Moves the hold point from the bone. |
| Rotation | vector [x,y,z] | DEGREES | [0.0,0.0,0.0] | Turns the hand on the bone. Only the arms of a held gun use it. |
| Depth | number | PIXELS | absent | How far the hand or the foot goes past the point. If the key is absent, the limb has its own value. |
| Slide | number | PIXELS | absent | How far the shoulder or the hip can move to reach the point. If the key is absent, the limb has its own value. |
| PalmShare | number | NONE | absent | How far the palm turns to its target: the centre of the wheel or PalmAt. Only an arm uses it. |
| Palm | number | DEGREES | absent | Turns the palm after PalmShare. Only an arm uses it. |
| PalmAt | vector [x,y,z] | PIXELS | absent | The point that the palm looks at. If the key is absent, it is the centre of the wheel. Only an arm uses it. |

## $.Cues[].Clip.Holds[].right_leg: limb hold

Where one limb holds a bone.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | "" | The bone that the limb holds. |
| Offset | vector [x,y,z] | PIXELS | [0.0,0.0,0.0] | Moves the hold point from the bone. |
| Rotation | vector [x,y,z] | DEGREES | [0.0,0.0,0.0] | Turns the hand on the bone. Only the arms of a held gun use it. |
| Depth | number | PIXELS | absent | How far the hand or the foot goes past the point. If the key is absent, the limb has its own value. |
| Slide | number | PIXELS | absent | How far the shoulder or the hip can move to reach the point. If the key is absent, the limb has its own value. |
| PalmShare | number | NONE | absent | How far the palm turns to its target: the centre of the wheel or PalmAt. Only an arm uses it. |
| Palm | number | DEGREES | absent | Turns the palm after PalmShare. Only an arm uses it. |
| PalmAt | vector [x,y,z] | PIXELS | absent | The point that the palm looks at. If the key is absent, it is the centre of the wheel. Only an arm uses it. |

## $.Cues[].Jolt[]: Jolt

A kick to a part that swings.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone to kick. It must have the motion "swing" and an Axis. |
| RotationRate | number | DEGREES_PER_SECOND | required | The speed of the kick. A positive value opens the hinge. |

## $.Cues[].Impulse: Impulse

A short push that moves bones. A bone reads it in Drive as impulse:<Name>.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Name | non-empty string | NONE | required | The name of the impulse. It has the form of a variable name. |
| Value | number | NONE | 1.0 | The value at the start. It goes down to 0. |
| Duration | number | SECONDS | 0.3 | The time in which the value goes down to 0. |

## $.Cues[].Throw: Throw

A part that flies away from the bone.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Model | non-empty string | NONE | required | The model file of the part. |
| Texture | non-empty string | NONE | required | The texture of the part. |
| Bone | non-empty string | NONE | absent | The bone of the model to draw, with all bones below it. If the key is absent, the full model is drawn. |
| Scale | number | NONE | 1.0 | The scale of the part. |
| Velocity | vector [x,y,z] | BLOCKS_PER_SECOND | [0.0,0.0,0.0] | The speed of the part along the axes of the bone. |
| Spread | vector [x,y,z] | BLOCKS_PER_SECOND | [0.0,0.0,0.0] | The largest random change of Velocity on each axis. |
| Rotation | vector [x,y,z] | DEGREES | [0.0,0.0,0.0] | The angles of the part at the start. |
| RotationVariation | vector [x,y,z] | DEGREES | [0.0,0.0,0.0] | The largest random change of Rotation on each axis. |
| Spin | vector [x,y,z] | DEGREES_PER_SECOND | [0.0,0.0,0.0] | How fast the part spins on each axis, in degrees per second. |
| SpinRandom | vector [x,y,z] | DEGREES_PER_SECOND | [0.0,0.0,0.0] | The largest random change of Spin on each axis, in degrees per second. |
| Duration | number | SECONDS | 10.0 | The time before the part starts to fade, from 0.05 to 60. |
| FadeDuration | number | SECONDS | 1.0 | How long the fade takes, from 0 to 5. |

## $.Cues[].Set: Set

Puts the rows of a craft cue set in the place of this row.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | non-empty string | NONE | required | The id of the cue set, a file in data/<pack>/cue_sets/. |

## Removed keys

- $.Cues[].Include: use Set.From
- $.Cues[].Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Cues[].Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Cues[].Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Cues[].Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Cues[].Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Cues[].Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Cues[].Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Cues[].Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Cues[].Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Cues[].Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Cues[].Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Cues[].Particles[].Distance: use Spacing
- $.Cues[].Particles[].IsBright: use Bright
- $.Cues[].Particles[].IsBlended: use Blended
- $.Cues[].Particles[].Pos: use Position
- $.Cues[].Particles[].Rot: use Rotation
- $.Cues[].Particles[].RotationRandomness: use RotationVariation
- $.Cues[].Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Cues[].Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Cues[].Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Cues[].Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Cues[].Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Cues[].Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Cues[].Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Cues[].Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Cues[].Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Cues[].Particles[].SubParticles: not supported; list the particles in the cue
- $.Cues[].Particles[].VelocityVector: use StartVelocity
- $.Cues[].Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Cues[].Particles[].SpreadFactorVertical: use VelocityVariation
- $.Cues[].Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Cues[].Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Cues[].Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Cues[].Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Cues[].Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Cues[].Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Cues[].Sound.SoundId: use Sample
- $.Cues[].Sound.Mode: use Mix
- $.Cues[].Sound.StartTime: use StartDuration
- $.Cues[].Sound.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Cues[].Sound.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Cues[].Sound.Layers[].SoundId: use Sample
- $.Cues[].Sound.Layers[].Rpm: use SpeedBand
- $.Cues[].Sound.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Cues[].Sound.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Cues[].Sound.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Cues[].Sound.Pilot.SoundId: use Sample
- $.Cues[].Sound.Pilot.StartTime: use StartDuration
- $.Cues[].Sound.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Cues[].Sound.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Cues[].Sound.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Cues[].Sound.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Cues[].Sound.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Cues[].Sound.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Cues[].Sound.Pilot.Layers[].SoundId: use Sample
- $.Cues[].Sound.Pilot.Layers[].Rpm: use SpeedBand
- $.Cues[].Sound.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Cues[].Sound.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Cues[].Sound.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Cues[].Sound.Heat.GainDb: use Gain
- $.Cues[].Sound.Heat.BrightDb: use Brightness
- $.Cues[].Sound.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Cues[].Sound.Heat.Level.From: use Start
- $.Cues[].Sound.Heat.Level.To: use End
- $.Cues[].Shake[].Pitch: use Movement.Pitch
- $.Cues[].Shake[].Yaw: use Movement.Yaw
- $.Cues[].Shake[].Roll: use Movement.Roll
- $.Cues[].Shake[].Frequency: use Movement.Frequency
- $.Cues[].Shake[].Hold: use Movement.Hold
- $.Cues[].Shake[].Decay: use Movement.Decay
- $.Cues[].Shake[].Damping: use Movement.Damping
- $.Cues[].Shake[].Random: use Movement.Random
- $.Cues[].Shake[].Inside: use Falloff.Inside
- $.Cues[].Shake[].Loudness: use Falloff.Loudness
- $.Cues[].Shake[].Radius: use Falloff.Radius
- $.Cues[].Shake[].Reach: use Falloff.Reach
- $.Cues[].Glare.Recover: delete this key. A shot makes the picture dark for one frame
- $.Cues[].Glare.Frames: delete this key. A shot makes the picture dark for one frame
- $.Cues[].Light.Laser.Mrad: use Divergence, degrees (Mrad x 0.0573)
- $.Cues[].Light.Laser.MinPx: use MinSize
- $.Cues[].Light.Laser.DotPx: use DotSize
- $.Cues[].Light.Laser.GlareDeg: use Glare
- $.Cues[].Light.Laser.Dot.CorePx: use CoreSize
- $.Cues[].Light.Laser.Dot.GlowPx: use GlowSize
- $.Cues[].Light.Laser.Dot.RingPx: use RingSize
- $.Cues[].Emissive.Spread.From: use Origin
- $.Cues[].Gain.From: use Start
- $.Cues[].Gain.To: use End
- $.Cues[].Heat.TemperatureC: use Temperature
- $.Cues[].Trail.LifeSeconds: use Lifetime
- $.Cues[].Trail.WidthPx: use Width
- $.Cues[].Trail.FadeInBlocks: use FadeInDistance
- $.Cues[].Trail.StepBlocks: use Spacing
- $.Cues[].Clip.Speed: use SpeedScale
- $.Cues[].Clip.Holds[].Seconds: use Duration
- $.Cues[].Clip.Holds[].left_arm.DepthPx: use Depth
- $.Cues[].Clip.Holds[].left_arm.SlidePx: use Slide
- $.Cues[].Clip.Holds[].left_arm.PalmDeg: use Palm
- $.Cues[].Clip.Holds[].right_arm.DepthPx: use Depth
- $.Cues[].Clip.Holds[].right_arm.SlidePx: use Slide
- $.Cues[].Clip.Holds[].right_arm.PalmDeg: use Palm
- $.Cues[].Clip.Holds[].left_leg.DepthPx: use Depth
- $.Cues[].Clip.Holds[].left_leg.SlidePx: use Slide
- $.Cues[].Clip.Holds[].left_leg.PalmDeg: use Palm
- $.Cues[].Clip.Holds[].right_leg.DepthPx: use Depth
- $.Cues[].Clip.Holds[].right_leg.SlidePx: use Slide
- $.Cues[].Clip.Holds[].right_leg.PalmDeg: use Palm
- $.Cues[].Jolt[].DegPerS: use RotationRate
- $.Cues[].Impulse.Seconds: use Duration
- $.Cues[].Throw.Rot: use Rotation
- $.Cues[].Throw.RotRandom: use RotationVariation
- $.Cues[].Throw.Seconds: use Duration
- $.Cues[].Throw.FadeSeconds: use FadeDuration
