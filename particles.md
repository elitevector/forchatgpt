# particles

## $: particle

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

## Removed keys

- $.Duration: use Lifetime, in seconds (ticks / 20)
- $.DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Distance: use Spacing
- $.IsBright: use Bright
- $.IsBlended: use Blended
- $.Pos: use Position
- $.Rot: use Rotation
- $.RotationRandomness: use RotationVariation
- $.RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.RelativeInheritedVelocityFactor: use InheritedShare
- $.ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.SubParticles: not supported; list the particles in the cue
- $.VelocityVector: use StartVelocity
- $.SpreadFactorHorizontal: use VelocityVariation
- $.SpreadFactorVertical: use VelocityVariation
- $.AxisAligned: use "RenderingOrientation": "fixed"
- $.GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
