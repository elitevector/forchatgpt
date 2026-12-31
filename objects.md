# objects

## $: object

One object that a player puts into the world.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| General | block General | NONE | required | The name, the usage text and the item. |
| Model | block object model | NONE | required | The model, its texture and its moving parts. |
| Body | block object body | NONE | {} | How the object touches the world, takes damage and stays on the ground. |
| Crew | block object crew | NONE | {} | The seats, the camera and the devices of the object. |
| Link | block object link | NONE | {} | The loaded chunks and the radar. |
| Weapons | block object weapons | NONE | {} | The mounts and the fire control. |
| Use | block object use | NONE | {} | What a player can do with the object. |
| Effects | block object effects | NONE | {} | The sounds, the particles and the variables. |

## $.General: General

The name and the texts of the item, and its place in the creative tab.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Name | text string or language map | NONE | required | The name of the item. |
| Short | text string or language map | NONE | absent | A short name for small places. If it is absent, Name applies. |
| Description | text string or language map | NONE | absent | The text in the tooltip. Each line break starts a new line. |
| Usage | text string or language map | NONE | absent | The text that tells how to use the item. If it is absent, the standard text for this kind of item applies. |
| Stack | integer 1..64 | NONE | absent | The largest number of items in one stack. In a document that is not an item document, this key also registers the item. |
| Order | integer | NONE | absent | The position of the item in the creative tab. |
| Hidden | boolean | NONE | false | If true, the item is not in the creative tab. |
| Editor | boolean | NONE | true | If true, the item is in the spawn menu of the map editor. |
| Icon | block Icon | NONE | absent | A 3D icon in the inventory. If it is absent, the flat item model applies. |
| DropsAs | platform id or a block with From | NONE | absent | The platform of the craft that the item becomes when a player drops it. |
| Unfinished | boolean | NONE | false | If true, the item has a mark that it is not complete. |
| AlwaysShowUsage | boolean | NONE | false | If true, the usage text always shows. If false, it shows only while the player holds a key. |
| Default | boolean | NONE | false | If true, this document is the default of its type in the pack. |
| ItemId | pack-relative item id | NONE | absent | The id of the item in the game, if it is not the file name. |
| Role | role id | NONE | absent | What a plan uses the craft for. Only for a platform. |
| RoundsPerItem | integer 1..1000 | NONE | absent | The number of rounds that one item loads. Only for a projectile. |

## $.General.Icon: Icon

A 3D model as the icon of the item in the inventory.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Size | number 0.0..1.0 | NONE | 1.0 | The share of the slot that the longer side of the picture fills. It must be above 0. |
| Turn | vector [x,y,z] | DEGREES | [0.0,0.0,0.0] | The rotation of the model around its centre: x, y, z. |
| Model | string | NONE | "" | The model of the icon. If it is empty, the model of the item applies. |
| Texture | string | NONE | "" | The texture of the icon. If it is empty, the texture of the model applies. |
| Bones | list of string | NONE | [] | The bones that the icon shows, together with all bones below them. If it is empty, the icon shows all bones. |

## $.Model: object model

The model, its texture and its moving parts.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| File | string | NONE | required | The model file, relative to the pack. |
| Texture | string | NONE | required | The texture file, relative to the pack. |
| Bones | list of bone rows | NONE | absent | The bones that move. If the key is absent, no bones move. |
| Mechanisms | list of mechanisms | NONE | [] | The parts that move from one state to another, for example doors. |
| Layers | list of texture layers | NONE | absent | Textures that lie on the texture of the model, the first one lowest. Each one shows while its condition is true. At most 8. |
| Visibility | block visibility | NONE | absent | How near a player must be to notice the object. If the key is absent, the object is always drawn. |

## $.Model.Bones[]: bone row

One part of the model that moves.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone or a list of them | NONE | required | The bone of the model. All bones below it move with it. With a list, each bone gets a row of its own with the same values. |
| Motion | bone motion id | NONE | required | How the bone moves. |
| Settings | object | NONE | absent | The settings of a behaviour of an add-on. The mod of the behaviour declares the keys. This key is permitted only beside the id of an add-on, for example mymod:nova. |
| Drive | list of block drive term | NONE | required | The values that move the bone. The game adds them. |
| Axis | axis [x, y, z] | NONE | [0.0,1.0,0.0] | The axis on which the bone turns. |
| RotationGain | number -3600.0..3600.0 | DEGREES | 1.0 | How far the bone turns for a Drive value of 1. For the motion "stroke": from one end to the other. |
| TranslationGain | number -16.0..16.0 | PIXELS | 0.0 | How far the bone moves for a Drive value of 1. Only the motion "shake" uses it. |
| RateScale | number 0.0..20.0 | NONE | 1.0 | Multiplies the speed of the motion "shake". |
| Frequency | number 0.05..20.0 | PER_SECOND | absent | How many strokes the part makes in a second. Only the motion "stroke" uses it. If the key is absent, it is 1. |
| Body | boolean | NONE | false | The bone and all bones below it are a separate body in the physics. |
| Joint | block joint | NONE | absent | How the bone is attached and how it turns. |
| Follow | block follow | NONE | absent | The bone takes its angle from a different bone. |
| Swing | block swing | NONE | absent | How the part swings. Only the motion "swing" uses it. |
| Rate | number -36000.0..36000.0 | DEGREES_PER_SECOND | absent | The speed of the turn at a Drive value of 1, in degrees per second. Only the motion "turn" uses it. |
| Detach | block detach | NONE | absent | When the part breaks off. The bone must have Body. The link of a track (the motion "gear") has no Body: the track tears. |
| Fade | block fade | NONE | absent | How the free part disappears. If the key is absent, it stays. |
| Lag | number 0.0..600.0 | SECONDS | 0.0 | The time in which the bone follows a change of Drive. Only the motions "turn", "hinge" and "shake" use it. |

## $.Model.Bones[].Drive[]: drive term

One value that moves the part.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Channel | variable name or impulse:<name> | NONE | required | The variable or the cue impulse to read. |
| Gain | number -1000.0..1000.0 | NONE | 1.0 | Multiplies the value. |

## $.Model.Bones[].Joint: joint

How a bone with its own body is attached and how it turns.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Style | revolute or fixed | NONE | required | How the bone is attached: "revolute" turns on its axis, "fixed" does not move. |
| Axis | axis [x, y, z] | NONE | [0.0,1.0,0.0] | The axis on which the bone turns. |
| MinAngle | number -36000..36000 | DEGREES | -180.0 | The lowest angle. |
| MaxAngle | number -36000..36000 | DEGREES | 180.0 | The highest angle. |
| MaxRate | number 0..36000 | DEGREES_PER_SECOND | 90.0 | How fast the bone turns to its target angle. |
| MaxTorque | number 0..1000000000 | NEWTON_METRES | 5000.0 | The largest torque of the motor. |
| Stiffness | number 0..1000000000 | NONE | 200.0 | How strongly the motor holds the target angle, in newton metres for each radian. |
| Damping | number 0..1000000000 | NONE | 40.0 | How strongly the motor slows the movement. |
| Continuous | boolean | NONE | false | The bone turns without limits and always goes the shortest way. |
| MaxAcceleration | number 0..1000000 | NONE | 0.0 | How fast the turn speeds up and slows down, in degrees per second squared. 0 has no limit. |
| Pivot | point [x, y, z] px | PIXELS | absent | The point on which the bone turns. If the key is absent, it is the pivot of the bone. |
| FreeDamping | number 0..1000000000 | NONE | absent | The damping while nothing drives the joint. If the key is absent, Damping is used. |
| Latch | block latch | NONE | absent | Holds the joint at one angle until a force breaks it loose. |
| Raise | block raise | NONE | absent | Changes the lower limit with the angle of a different bone. |

## $.Model.Bones[].Joint.Latch: latch

Holds a joint at one angle until a force breaks it loose.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| At | number | DEGREES | required | The angle that the latch holds. |
| Within | number 0.01..90 | DEGREES | 2.0 | The latch closes and holds within this distance from its angle. |
| HoldTorque | number 0..1000000000 | NEWTON_METRES | required | The largest torque of the latch. |
| Stiffness | number 0..1000000000 | NONE | absent | How strongly the latch holds its angle, in newton metres for each radian. If the key is absent, Stiffness of the joint is used. |
| Damping | number 0..1000000000 | NONE | absent | How strongly the latch slows the joint. If the key is absent, Damping of the joint is used. |
| ReleaseForce | number 1..1000000000 | NEWTONS | absent | A shock with this force opens the latch. If the key is absent, a shock does not open it. |

## $.Model.Bones[].Joint.Raise: raise

Changes the lower limit of the joint with the angle of a different bone. For example, a gun goes above the hull.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone whose angle sets the limit. It must have a revolute joint. |
| Zones | list of block raise zone | NONE | required | The ranges, in the order of Start. |

## $.Model.Bones[].Joint.Raise.Zones[]: raise zone

A range of angles of the other bone, with the lower limit of this joint in it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Start | number 0..180 | DEGREES | required | The angle where the range starts. |
| End | number 0..180 | DEGREES | required | The angle where the range ends. |
| MinAngle | number -36000..36000 | DEGREES | required | The lower limit of this joint in the range. |

## $.Model.Bones[].Follow: follow

The bone takes its angle from a different bone.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone to follow. |
| Ratio | number | NONE | 1.0 | Multiplies the angle of that bone. |
| AngleOffset | number | DEGREES | 0.0 | Adds this angle after Ratio. |
| MinAngle | number -36000..36000 | DEGREES | -180.0 | The lowest angle of the result. |
| MaxAngle | number -36000..36000 | DEGREES | 180.0 | The highest angle of the result. |
| Plus | list of block follow term | NONE | [] | More bones whose angles are added. |

## $.Model.Bones[].Follow.Plus[]: follow term

One more bone whose angle is added.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone to follow. |
| Ratio | number | NONE | 1.0 | Multiplies the angle of that bone. |

## $.Model.Bones[].Swing: swing

How a hanging part swings.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Frequency | number 0.1..20 | PER_SECOND | 1.5 | How fast the part swings back. A lower value is looser. |
| DampingRatio | number 0..1 | NONE | 0.3 | How fast the swing stops. 0 does not stop it, 1 stops it without a second swing. |
| MaxAngle | number 0..180 | DEGREES | 30.0 | The largest angle of the swing. |
| Blocks | boolean | NONE | true | Solid blocks push the part away. |
| Axis | axis [x, y, z] | NONE | absent | The axis of a hinged part. If the key is absent, the part swings in all directions. |
| SideMax | number 0..90 | DEGREES | 0.0 | How far a hinged part can lean to the side of its hinge. |
| MinAngle | number -180..0 | DEGREES | absent | The largest angle of a hinged part in the other direction. If the key is absent, it is equal to MaxAngle. |

## $.Model.Bones[].Detach: detach

When a part with its own body breaks off, or when a track tears.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ShockForce | number 1..1000000000 | NEWTONS | absent | A shock with this force breaks the part off. If the key is absent, a shock does not break it off. |
| Lost | boolean | NONE | false | The part breaks off when it has no health left. |
| BlastImpulse | number 1..1000000000 | NONE | absent | An explosion that gives the part more than this impulse breaks it off, in newton-seconds. The part flies away. A track tears when one of its links gets more than this impulse. If the key is absent, an explosion does not break the part off. |
| ImpactImpulse | number 1..1000000000 | NONE | absent | A blow of another craft that gives the part more than this impulse breaks it off, in newton-seconds. The impulse is the closing speed multiplied by m * M / (m + M). m is the mass of the part, and M is the mass of the other craft. If the key is absent, a blow does not break it off. |
| With | list of model bone | NONE | [] | Other bones that break off with this one. Each of them must have a Detach block. |
| Bend | block bend | NONE | absent | How an explosion bends the wheel when it does not break it off. Only a wheel (the motion "gear" with Body) uses it. If the key is absent, an explosion does not bend the wheel. |
| MaxThrowSpeed | number 0.1..1000 | BLOCKS_PER_SECOND | absent | The greatest speed that an explosion gives the part when it breaks it off. The craft takes the rest of the push. If the key is absent, only the MaxThrowSpeed of the explosion limits it. |

## $.Model.Bones[].Detach.Bend: bend

How an explosion bends a wheel that stays on the craft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Impulse | number 1..1000000000 | NONE | required | An explosion that gives the wheel more than this impulse bends it, in newton-seconds. It must be less than the BlastImpulse of the wheel. |
| MaxAngle | number 1..60 | DEGREES | required | The largest angle of the bent wheel. The bend grows with the impulse up to this angle. |

## $.Model.Bones[].Fade: fade

How a loose part or a dropped item fades out and goes away.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Delay | number 0..3600 | SECONDS | required | The time from the first contact with the ground to the start of the fade. |
| Duration | number 0..600 | SECONDS | 10.0 | How long the fade takes. |

## $.Model.Mechanisms[]: mechanism

A door, a hatch or a lift. It moves between named states.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the mechanism. |
| States | map of state phases | NONE | required | The phase of each state, from 0 to 1, or "free". The first state is the state at the start. |
| Duration | number 0.01..3600 | SECONDS | required | The time to go from phase 0 to phase 1. |
| Keys | map of [from, to] or block mechanism key | NONE | {} | How each bone turns. |
| Clip | string | NONE | absent | A clip that plays from phase 0 to phase 1. It replaces Keys. |
| Triggers | list of block mechanism trigger | NONE | [] | What moves the mechanism, in order. |
| Operate | control or anyone | NONE | "control" | Who can use a place that moves the mechanism: "control" or "anyone". |
| Aperture | number 0..1 | NONE | 0.0 | How much of the cab the mechanism opens when it is not in its first state. Outside sounds then come in. |

## $.Model.Mechanisms[].Keys{}: mechanism key

How a bone turns while the mechanism moves from phase 0 to phase 1.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| At | list of numbers | NONE | required | The phases, from the lowest to the highest. |
| Angle | list of numbers | DEGREES | required | The angle at each phase. |
| Ease | linear, smooth, in, out or inout | NONE | "linear" | How the speed changes between two phases. |
| Position | list of point [x,y,z] | PIXELS | absent | The position [x, y, z] at each phase. It only moves the picture. |

## $.Model.Mechanisms[].Triggers[]: mechanism trigger

Moves the mechanism to a state when a condition becomes true.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition block | NONE | required | The condition. It reads the variables of the craft. |
| State | string | NONE | required | The state to go to when the condition becomes true. "next" goes to the next state. |
| Else | string | NONE | absent | The state to go to when the condition becomes false. If the key is absent, the mechanism stays. |

## $.Model.Layers[]: texture layer

One texture that lies on the texture of a model.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the layer, in the form [a-z0-9_]+. Two layers cannot have the same id. |
| Texture | string | NONE | required | The texture file of the layer. Where it is clear, the texture below shows. |
| While | condition block | NONE | {} | The layer shows while this condition is true. If the key is absent, it always shows. |

## $.Model.Visibility: visibility

A player sees the thing only when he is near and looks at its place.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Distance | number 0.5..256.0 | BLOCKS | required | How near a player must be to see a thing that has the colour of its ground, by day, with no zoom. |
| Angle | number 1.0..180.0 | DEGREES | 20.0 | How far from the middle of the view the thing can be. A zoom makes the angle smaller. |
| Time | number 0.0..30.0 | SECONDS | 0.6 | How long the thing takes to appear. |
| Memory | number 0.0..600.0 | SECONDS | 8.0 | How long the thing stays when the player looks away. |
| When | condition | NONE | absent | The rule applies only while this condition is true. If the key is absent, the rule always applies. |

## $.Body: object body

How the object touches the world, takes damage and stays on the ground.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Collision | block collision | NONE | absent | The solid boxes of the object and its part groups. If the key is absent, they come from the model. |
| Hull | block hull | NONE | absent | The health of the object. |
| Anchor | block anchor | NONE | absent | The forces that tear the anchor of the wrench out of the ground. |
| Bury | block bury | NONE | absent | A player can bury the object. In the ground it has no physics body. An object with mounts, with fire control or with a bone that has a body cannot have it. |

## $.Body.Collision: collision

The solid boxes of the craft and the properties of its parts.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Model | string | NONE | "" | The model file with the boxes. If it is empty, it is the file with the name of the drawn model in bedrock/collision. |
| Enabled | boolean | NONE | true | If it is false, nothing can touch the craft. |
| CenterOfMass | vector [x,y,z] | PIXELS | absent | The centre of mass. If the key is absent, it comes from the masses of the groups. |
| Pivot | vector [x,y,z] | PIXELS | absent | The point of the model that is the position of the craft in the world. |
| Material | penetration material | NONE | absent | The penetration table for a round that goes through. If the key is absent, there is none. |
| Armor | armor class id | NONE | absent | The armour class of the craft. If the key is absent, the craft has no armour. |
| Scale | number 0.001..100.0 | NONE | absent | The scale of the collision model of a hand gun. If the key is absent, it is 1. |
| Box | list of string | NONE | absent | Makes one box around these bones of the model. An empty list uses all bones. |
| Groups | list of block collision group | NONE | [] | The properties of the parts of the model. |

## $.Body.Collision.Groups[]: collision group

What some collision bones are: their mass, armour, health and cover.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the group. Seats and engine modules use it. |
| Bones | list of model bone | NONE | [] | The collision bones of the group. A group without bones is the rest of the hull. |
| Mass | number 1.0E-9..1000000000 | KG | absent | The full mass of the group. The mass of the craft is the sum of all groups. |
| CenterOfMass | vector [x,y,z] | PIXELS | absent | The centre of mass of the group. The group must have only one bone. |
| Friction | number 0..2 | NONE | absent | The friction of the surface. If the key is absent, the engine sets it. |
| Material | play material | NONE | absent | The material of a part that the player can move in the item viewer. |
| Armor | armor class id | NONE | absent | The armour class of the group. If the key is absent, it is the class of the craft. |
| Era | number 0..1 | NONE | absent | Reactive armour: the part of the damage of a shaped charge that it removes. |
| Health | integer 1..1000000 | NONE | absent | The health of the part. The group must have only one bone. If the key is absent, the part uses the health of the hull. |
| Damage | number 0..1 | NONE | absent | The part of the damage to this group that the hull also takes. If the key is absent, the hull takes all of it. |
| Cover | boolean | NONE | absent | The group stops the rain above the area below it. If no group has this key, the full hull stops the rain. |
| SplashSpeed | number 0..20 | BLOCKS_PER_SECOND | absent | How fast a rain drop jumps off the surface. If the key is absent, it is 3. |
| Keyed | boolean | NONE | false | The bones follow a clip or a mechanism and have no body of their own. |

## $.Body.Hull: hull

The health of the hull, the fire and the repair.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Health | integer 1..2147483647 | NONE | 100 | The health of the hull when it is new. |
| FireImmune | boolean | NONE | false | The craft does not burn in fire or lava. |
| Regeneration | block hull regeneration | NONE | {"Delay":0.0,"FullDuration":0.0} | How the hull repairs itself. If the key is absent, it does not. |
| BlastResistance | number 0..1000 | KG | 0.0 | The mass of high explosive that does only one half of its damage to the hull, while the parts take the full damage. It works for a round whose "Blast" or "Thermobaric" has an "ArmorClass". 0 is no resistance. A mine with no more than this mass does no damage to the crew. |
| Crash | block crash | NONE | absent | How a crash breaks the hull. If the key is absent, one contact takes 100 health at most. |

## $.Body.Hull.Regeneration: hull regeneration

How the hull and its parts repair themselves.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Delay | number 0..3600 | SECONDS | 60.0 | The time after the last damage before the repair starts. |
| FullDuration | number 0.05..36000 | SECONDS | 1200.0 | The time of a repair from no health to full health. |

## $.Body.Hull.Crash: crash

How a crash breaks the hull.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| SafeSpeed | number 0..200 | BLOCKS_PER_SECOND | 4.0 | The speed of a contact with the ground up to which the hull gets no damage. |
| LossSpeed | number 0.1..200 | BLOCKS_PER_SECOND | 14.0 | The speed of a contact from which the hull loses all its health. It must be more than SafeSpeed. |
| SideShare | number 0.05..1 | SHARE | 0.5 | The share of the two speeds that the hull bears on its nose, its sides and its roof. |
| Blast | projectile id or a block with From | NONE | "" | The round whose warhead goes off when the hull breaks with fuel in the tank. If the key is absent, there is no blast. |
| BlastFuel | number 0..1 | SHARE | 0.2 | The least share of fuel in the tank for the blast. |
| NoHealthBlast | number 0..1 | SHARE | 0.25 | For a craft with no health that falls: where the blast starts between SafeSpeed (0) and LossSpeed (1). |
| BlastCrewDamage | number 0..1000 | NONE | 16.0 | The damage of the blast to each player in the craft. |
| NearJolt | number 0..10 | NONE | 1.4 | Multiplies the damage of the crash for a seat at the place of the contact. The seat needs ImpactSpeed. |
| FarJolt | number 0..10 | NONE | 0.7 | Multiplies the damage of the crash for a seat 7 blocks or more from the contact. |
| Parts | list of block crash part | NONE | [] | The parts that break before the hull does. |

## $.Body.Hull.Crash.Parts[]: crash part

A part that breaks in a crash.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Group | string | NONE | required | The Id of the collision group that loses its health. The group must have Health. |
| Bones | list of string | NONE | [] | The collision bones whose contact breaks the part. If the list is empty, a contact of each bone breaks it. |
| Speed | number 0.1..200 | BLOCKS_PER_SECOND | required | The speed of the contact from which the part has no health left. A slower contact takes a part of its health. |

## $.Body.Anchor: anchor

The forces that tear the anchor of the wrench out of the ground.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| BreakForce | number 0..1000000000 | NEWTONS | 20000.0 | The force that tears the anchor out. |
| BreakTorque | number 0..1000000000 | NEWTON_METRES | 20000.0 | The torque that tears the anchor out. |

## $.Body.Bury: bury

A player can bury the object.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Depth | number 0.01..1.0 | BLOCKS | 0.125 | How far the object goes down. |
| Cover | number 0.05..1.0 | SHARE | 0.35 | The part of the lid that shows the look of the block. |
| Bones | list of model bone | NONE | [] | The bones that stay above the ground. |
| Blocks | list of string | NONE | ["#minecraft:mineable/shovel"] | The blocks and the block tags where a player can bury it. |
| Soil | block fresh soil | NONE | absent | The spot of fresh soil. If the key is absent, there is no spot. |

## $.Body.Bury.Soil: fresh soil

The spot of fresh soil around a buried object.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Radius | number 0.1..4.0 | BLOCKS | required | The radius of the spot. |
| Life | number 1.0..1000000.0 | SECONDS | required | The time until the spot is gone. Rain removes it 4 times faster. |

## $.Crew: object crew

The seats, the camera and the devices of the object.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Camera | block Camera | NONE | absent | The camera of the player who controls the object. |
| Devices | list of device rows | NONE | [] | The devices of the object, for example a radar. |
| Seats | list of seats | NONE | [] | The seats. An empty list gives one standard seat. |

## $.Crew.Camera: camera

Where the eye is, how it moves and what the player sees.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | "camera" | The bone of the eye. |
| Mount | mount id | NONE | "" | How the camera moves: bolted, stabilized or turret. If it is empty, the engine selects it. An unknown id is bolted. |
| OperatorTilt | boolean | NONE | false | The camera angle setting of the player tilts the camera. |
| Gimbal | boolean | NONE | false | The camera keeps the horizon level. It turns with the yaw of the craft, but not with its pitch and roll. |
| GimbalLimits | block gimbal limits | NONE | {} | How far a camera or a seeker that turns by itself can turn. |
| Tilt | block gimbal limits | NONE | {"PitchUp":35.0} | How far the player can tilt this camera. |
| FreeLook | boolean | NONE | false | While the player holds the free look key, the mouse turns the camera around the craft. |
| Chase | block camera chase | NONE | {} | The camera behind the craft in third person. |
| Views | list of view ids: first, chase, front, none twice | NONE | ["first","chase","front"] | The views that the camera key selects, in order. The first one is used at the start. |
| FieldOfView | number 0.0..180.0 | DEGREES | absent | The horizontal field of view. 0 uses the setting of the player. If the key is absent, a seat uses the game setting and other cameras use 70. |
| Interface | interface id or a block with From | NONE | "" | The interface on the picture. If it is empty, there is none. |
| Lens | block Lens | NONE | absent | The lens or eyepiece through which the player looks. |
| Aspect | [width, height], both above 0 | NONE | [0.0,1.0] | The width of the picture divided by its height. 0 fills the window. |
| OpticalZoom | boolean | NONE | false | The mouse wheel changes the zoom without stops. |
| Zoom | list of zoom stops | NONE | [1.0,3.0,7.0] | The zoom stops, from the lowest to the highest. |
| ZoomBlur | number 0.0..16.0 | NONE | 0.0 | More blur in the thermal picture at the highest zoom stop. 0 adds none. |
| AimZoom | number 1.0..16.0 | NONE | 1.0 | The magnification while the player holds the use button. 1 turns it off. |
| Aim | number 0.01..5.0 | SECONDS | 0.15 | The time to raise the eye to the sight, and to lower it. |
| AimEase | ease: linear, smooth, in, out or inout | NONE | "smooth" | How the speed of that movement changes. |
| FullResolution | boolean | NONE | absent | Draws the picture at the full resolution of the window. |
| HidesPropellers | boolean | NONE | absent | The player who controls the craft does not see its propellers. |
| HidesAirframe | boolean | NONE | false | The player who controls the craft does not see the craft in first person. |
| Feed | string | NONE | "" | The id of the receiver that gets the picture. If it is empty, the first receiver gets it. |
| Sensors | block camera sensors | NONE | {"Availability":"off"} | The sensors of the camera, for example thermal. |
| Switch | block picture switch | NONE | {} | The short dark moment when the picture changes. |

## $.Crew.Camera.GimbalLimits: gimbal limits

How far the camera can turn from its centre.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| YawLeft | number 0.0..180.0 | DEGREES | 180.0 | The largest angle to the left. |
| YawRight | number 0.0..180.0 | DEGREES | 180.0 | The largest angle to the right. |
| PitchUp | number 0.0..90.0 | DEGREES | 90.0 | The largest angle up. |
| PitchDown | number 0.0..90.0 | DEGREES | 90.0 | The largest angle down. |

## $.Crew.Camera.Tilt: gimbal limits

How far the camera can turn from its centre.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| YawLeft | number 0.0..180.0 | DEGREES | 180.0 | The largest angle to the left. |
| YawRight | number 0.0..180.0 | DEGREES | 180.0 | The largest angle to the right. |
| PitchUp | number 0.0..90.0 | DEGREES | 90.0 | The largest angle up. |
| PitchDown | number 0.0..90.0 | DEGREES | 90.0 | The largest angle down. |

## $.Crew.Camera.Chase: camera chase

The camera behind the craft in third person (F5).

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | "" | The bone that the camera turns around. If it is empty, the camera turns around the centre of the craft. |
| Distance | number 1.0..64.0 | BLOCKS | 4.0 | How far the camera is behind that point. |
| Pitch | number -80.0..85.0 | DEGREES | 15.0 | How far the camera is above that point, as an angle. The camera looks down by the same angle. |
| FollowPitch | boolean | NONE | false | The camera also follows the pitch of the usual view. |
| Side | number -16.0..16.0 | BLOCKS | 0.0 | Moves the camera to the right. |
| Up | number -16.0..16.0 | BLOCKS | 0.0 | Moves the camera up. |
| Orbit | chase orbit: key or mouse | NONE | "key" | How the player turns the camera: "key" while the free look key is held, "mouse" at all times. |

## $.Crew.Camera.Lens: lens

The lens of a sight or a camera.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Ocular | model bone | NONE | absent | The model bone of the glass at the eye. Use Ocular or Oculars, not both. |
| Oculars | list of model bone | NONE | absent | The model bones of the glasses at the eyes, one for each glass plate. |
| Objective | model bone | NONE | "" | The model bone of the front glass. |
| ObjectiveSize | number 1.0..120.0 | MILLIMETRES | 24.0 | The diameter of the front glass. It sets the size of the exit pupil. |
| EyeRelief | number 0.0..1.0 | BLOCKS | 0.0 | The distance from the eye to the glass. 0 uses the distance of the aim. |
| EyePupil | number 1.0..20.0 | MILLIMETRES | 6.0 | The diameter of the pupil of the eye. ExitPupil uses it. |
| Reticle | string | NONE | "" | The texture of the reticle. If it is empty, there is no texture. |
| Plane | plane | NONE | "SFP" | FFP: the reticle grows with the zoom. SFP: the reticle keeps its size. |
| ReticleZoom | number 0.0..64.0 | NONE | 0.0 | The zoom at which an FFP reticle has its true size. 0 uses the first zoom of the aim. |
| Distortion | number 0.0..0.5 | NONE | 0.06 | The barrel distortion at the rim, at a zoom of 4. It grows with the zoom. |
| Aberration | number 0.0..5.0 | PERCENT | 0.4 | The colour fringe at the rim, at a zoom of 4. It grows with the zoom. |
| Shape | shape | NONE | "ROUND" | The outline of the picture: ROUND is a circle, GLASS is the outline of the glass. |
| ApparentFieldOfView | number 0.0..90.0 | DEGREES | 0.0 | The angle of the picture that the eye sees. 0 calculates it from the glass and FieldStop. |
| FieldStop | number 0.3..1.0 | NONE | 0.9 | The share of the glass radius that the picture fills, if ApparentFieldOfView is 0. |
| Window | boolean | NONE | false | If true, the outline of the glass limits the picture, and there is no dark tube around it. |
| ExitPupil | boolean | NONE | true | If true, the picture becomes dark when the eye is not on the axis of the lens. |
| ReticleBlend | reticle blend | NONE | "COVER" | COVER draws the reticle over the picture. LIGHT adds the reticle to the picture as light. |
| PictureMargin | number 1.0..3.0 | NONE | 1.05 | The field of the second picture, as a factor of the field that the player sees. |
| SensorSize | integer 0..2048 | PIXELS | 0 | The largest height of the second picture. The glass then shows its separate pixels. 0 has no limit. |
| Display | boolean | NONE | false | If true, the glass is a screen. It shows where the device points, not where the eye looks through it. |
| DisplayFollow | number 0.0..1.0 | SHARE | 1.0 | The share of the turn of the device that the picture of a Display follows. |
| Picture | boolean | NONE | true | If true, the glass shows a second picture. If false, it shows the world behind it. |
| Idle | idle | NONE | "MODEL" | What the glass shows while the player does not aim. NONE: nothing. MODEL: its texture. GLASS: the world. TUBE: the inside of the tube. |
| TubeColor | colour "#RRGGBB" | NONE | "#121212" | The colour of the inside of the tube, if Idle is TUBE. |
| Vignette | number 0.0..1.0 | SHARE | 0.15 | The darkness at the rim, at a zoom of 4. 1 is black. |
| VignetteFrom | number 0.0..0.99 | SHARE | 0.6 | The share of the radius at which the dark rim starts. |
| VignetteGrowth | number 0.0..2.0 | NONE | 0.5 | How quickly the dark rim grows with the zoom. 0 keeps it the same. |
| GlassTint | list of 3 numbers 0.0..1.0 | NONE | [0.02,0.01,0.035] | The red, green and blue light that the coating adds at one side of the glass. |
| GlassTintFar | list of 3 numbers 0.0..1.0 | NONE | [0.008,0.025,0.02] | The red, green and blue light that the coating adds at the opposite side of the glass. |
| Glint | number 0.0..1.0 | SHARE | 0.04 | The strength of the highlight on the glass. |
| GlintAt | list of 2 numbers -2.0..2.0 | NONE | [-0.45,0.5] | The [x, y] position of the highlight. The rim of the glass is at 1. |
| GlintRadius | number 0.01..4.0 | NONE | 0.45 | The radius of the highlight. The radius of the glass is 1. |
| Absorb | number 0.0..1.0 | SHARE | 0.0 | The share of the light of the world that the glass absorbs, if Picture is false. |
| Transmit | list of 3 numbers 0.0..1.0 | NONE | [1.0,1.0,1.0] | The share of red, green and blue light that passes through the glass. |
| Dot | block dot | NONE | absent | The reticle that the lens draws. If it is absent, only the texture of Reticle shows. |

## $.Crew.Camera.Lens.Dot: dot

The reticle that the lens draws: a dot, a ring and marks.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number | DEGREES | 0.016666666666666666 | The diameter of the dot. 0 draws no dot. |
| Color | colour "#RRGGBB" | NONE | "#FF1E0F" | The colour of the reticle. |
| Brightness | number 0.0..4.0 | NONE | 1.0 | The brightness of the reticle. |
| GlowAngle | number | DEGREES | 0.16666666666666666 | The radius of the glow around the lines. |
| Glow | number 0.0..2.0 | NONE | 0.45 | The strength of the glow, as a factor of the light of the reticle. |
| MinSize | number 0.0..16.0 | PIXELS | 0.9 | The smallest radius of the dot and the smallest width of a line on the screen. |
| GlowMin | number 0.0..64.0 | PIXELS | 4.0 | The smallest radius of the glow on the screen. |
| GlowShape | list of 4 numbers 0.0..1000.0 | NONE | [0.7,3.0,0.3,25.0] | The shape of the glow, as [a, b, c, d]. At q glow radii, the glow is a * exp(-b q^2) + c / (1 + d q^2). |
| Centre | list of 3 numbers 0.0..1.0 | NONE | [0.15,0.08,0.05] | The red, green and blue light that a bright line has in its middle. |
| Ring | block ring | NONE | absent | The ring around the dot. If it is absent, there is no ring. |
| Edge | list of 3 numbers 0.0..60.0 | NONE | [0.0,0.0,1.0] | The outline of each line, as [width in minutes of angle, opacity, brightness]. A width of 0 draws no outline. |
| Levels | list of [light, factor] | NONE | [] | The brightness factor by the light of the world behind the sight. Each step is [light 0 to 1, factor]. An empty list always uses Brightness. |
| Shade | list of 2 numbers 0.0..60.0 | NONE | [0.0,0.0] | The shade of the world under the lines, as [width in minutes of angle, strength]. 0 makes no shade. |
| Opacity | number 0.0..1.0 | SHARE | 1.0 | How much of the world the lines cover. |
| Under | list of 3 numbers 0.0..1.0 | NONE | [1.0,1.0,1.0] | The share of the red, green and blue light of the world that stays under the lines. |
| Marks | block marks | NONE | absent | The marks of the reticle. If they are absent, there are no marks. |

## $.Crew.Camera.Lens.Dot.Ring: ring

A ring around the dot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number | DEGREES | required | The diameter of the ring. |
| Width | number | DEGREES | 0.020000000794728596 | The width of the line of the ring. |
| Marks | 0 or 4 | NONE | 0 | The number of tick marks. The marks are at 12, 3, 6 and 9 o'clock. |
| TickAngle | number | DEGREES | 0.17333332697550455 | The length of a tick mark. |
| TickWidth | number | DEGREES | 0.022000000874201456 | The width of a tick mark. |
| GapAngle | number | DEGREES | 0.0 | The gap that the ring leaves around each tick mark. 0 makes no gap. |

## $.Crew.Camera.Lens.Dot.Marks: marks

A reticle that is made of marks.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Unit | unit | NONE | "MOA" | The unit of all lengths in the marks: MOA is minutes of angle, MIL is milliradians. |
| Fit | block fit | NONE | absent | The zoom at which the marks fit the field stop. If it is absent, the marks show true angles. |
| Width | number 0.001..100.0 | NONE | 1.0 | The width of each line that has no Width of its own. |
| Extent | number 0.0..2000.0 | NONE | 0.0 | The distance from the centre to the side of the drawn area. 0 fits the area to the marks. |
| Reach | number 0.01..100.0 | NONE | 2.0 | The distance from a mark at which its glow and its outline stop. |
| Rows | list of block mark | NONE | required | The marks of the reticle. |
| Rangefinder | block rangefinder | NONE | absent | The range display. If it is absent, the sight does not read the range. |

## $.Crew.Camera.Lens.Dot.Marks.Fit: fit

How the marks fit the field stop.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Zoom | number 1.0..64.0 | NONE | required | The zoom at which the field stop has the radius of Units. |
| Units | number 0.001..10000.0 | NONE | required | The radius of the field stop at this zoom, in the units of the marks. |

## $.Crew.Camera.Lens.Dot.Marks.Rows[]: mark

One mark of a reticle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Shape | mark kind | NONE | required | The shape of the mark: LINE, DOT, RING, POLY, TEXT, PATH or ARC. |
| Start | [x, y] or angle | NONE | absent | The start point of a LINE, or the start angle of an ARC in degrees. |
| End | [x, y] or angle | NONE | absent | The end point of a LINE, or the end angle of an ARC in degrees. The end angle is larger than the start angle. |
| At | [x, y] | NONE | absent | The centre of a DOT, a RING or an ARC, or the position of a TEXT. If it is absent, a RING or an ARC is at the centre of the sight. |
| Size | number 0.001..1000.0 | NONE | absent | The diameter of a DOT, a RING or an ARC, or the height of a TEXT. |
| Width | number 0.001..100.0 | NONE | absent | The width of the line. If it is absent, the mark uses the Width of the reticle. |
| Points | list of [x, y] | NONE | [] | The points of a POLY or a PATH. A POLY has 3 or more points, and a PATH has 2 or more. |
| Closed | boolean | NONE | false | If true, the last point of a PATH connects to the first point. |
| Text | string | NONE | absent | The characters of a TEXT. {n} is replaced by Number, and {range} by the reading of the rangefinder. |
| Align | align | NONE | "CENTRE" | The part of the text that is at At: LEFT, CENTRE or RIGHT. |
| Number | [first, step] | NONE | absent | The number for {n} in the first copy, and the step from copy to copy. |
| Repeat | list of up to 2 steps | NONE | [] | The copies of the mark. Two steps make a grid. |
| Mirror | mirror | NONE | "NONE" | The mirrored copies of the mark. X copies it to the opposite side, Y copies it up or down, and XY does both. NONE makes no copy. |
| Origin | origin | NONE | absent | The place of a rangefinder mark: CENTRE is the sight line, IMPACT is where the round arrives. If it is absent, a mark with a Range uses IMPACT. |
| Range | number 0.001..100000.0 | NONE | absent | The range that an IMPACT mark shows, in the Unit of the rangefinder. If it is absent, the mark uses the reading. |
| Lit | boolean | NONE | absent | If true, a rangefinder mark is light. If it is absent, only a mark without a Range is light. |

## $.Crew.Camera.Lens.Dot.Marks.Rows[].Repeat[]: repeat step

A series of copies of a mark.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Count | integer 1..20000 | NONE | required | The number of marks in the series. The first mark is the original. |
| Step | list of 2 numbers -1000.0..1000.0 | NONE | required | The [x, y] distance from one mark to the next, in the units of the marks. |

## $.Crew.Camera.Lens.Dot.Marks.Rangefinder: rangefinder

The range display of the sight.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Hold | number 0.05..5.0 | SECONDS | 0.5 | How long the sight must stay on one range before it shows a reading. |
| Steady | number 0.0..0.5 | SHARE | 0.05 | The largest range change that does not start Hold again, as a share of the range. A change of 1 block never starts it again. |
| Reach | number 10.0..4000.0 | BLOCKS | 1000.0 | The longest range that the sight reads. |
| Unit | unit | NONE | "M" | The unit of the reading and of each Range: M is metres, YD is yards. |
| Color | colour "#RRGGBB" | NONE | "#FFFFFF" | The colour of the light of the display. |
| Glow | number 0.0..2.0 | NONE | 0.5 | The strength of the glow around the lit marks. |
| Rows | list of block mark | NONE | required | The marks that the display adds to the reticle. |

## $.Crew.Camera.Lens.Dot.Marks.Rangefinder.Rows[]: mark

One mark of a reticle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Shape | mark kind | NONE | required | The shape of the mark: LINE, DOT, RING, POLY, TEXT, PATH or ARC. |
| Start | [x, y] or angle | NONE | absent | The start point of a LINE, or the start angle of an ARC in degrees. |
| End | [x, y] or angle | NONE | absent | The end point of a LINE, or the end angle of an ARC in degrees. The end angle is larger than the start angle. |
| At | [x, y] | NONE | absent | The centre of a DOT, a RING or an ARC, or the position of a TEXT. If it is absent, a RING or an ARC is at the centre of the sight. |
| Size | number 0.001..1000.0 | NONE | absent | The diameter of a DOT, a RING or an ARC, or the height of a TEXT. |
| Width | number 0.001..100.0 | NONE | absent | The width of the line. If it is absent, the mark uses the Width of the reticle. |
| Points | list of [x, y] | NONE | [] | The points of a POLY or a PATH. A POLY has 3 or more points, and a PATH has 2 or more. |
| Closed | boolean | NONE | false | If true, the last point of a PATH connects to the first point. |
| Text | string | NONE | absent | The characters of a TEXT. {n} is replaced by Number, and {range} by the reading of the rangefinder. |
| Align | align | NONE | "CENTRE" | The part of the text that is at At: LEFT, CENTRE or RIGHT. |
| Number | [first, step] | NONE | absent | The number for {n} in the first copy, and the step from copy to copy. |
| Repeat | list of up to 2 steps | NONE | [] | The copies of the mark. Two steps make a grid. |
| Mirror | mirror | NONE | "NONE" | The mirrored copies of the mark. X copies it to the opposite side, Y copies it up or down, and XY does both. NONE makes no copy. |
| Origin | origin | NONE | absent | The place of a rangefinder mark: CENTRE is the sight line, IMPACT is where the round arrives. If it is absent, a mark with a Range uses IMPACT. |
| Range | number 0.001..100000.0 | NONE | absent | The range that an IMPACT mark shows, in the Unit of the rangefinder. If it is absent, the mark uses the reading. |
| Lit | boolean | NONE | absent | If true, a rangefinder mark is light. If it is absent, only a mark without a Range is light. |

## $.Crew.Camera.Lens.Dot.Marks.Rangefinder.Rows[].Repeat[]: repeat step

A series of copies of a mark.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Count | integer 1..20000 | NONE | required | The number of marks in the series. The first mark is the original. |
| Step | list of 2 numbers -1000.0..1000.0 | NONE | required | The [x, y] distance from one mark to the next, in the units of the marks. |

## $.Crew.Camera.Sensors: camera sensors

The sensors of a camera or a sight, for example thermal.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Availability | sensor availability: off, toggle or only | NONE | required | "off" has no sensor, "toggle" lets the player switch it, "only" always shows it. |
| Ids | list of sensor preset ids | NONE | ["mcs:thermal"] | The ids of the sensor presets. |
| Zoom | list of zoom stops | NONE | absent | The zoom stops while a sensor is on. If the key is absent, the stops of the camera are used. |
| AimZoom | number 1.0..16.0 | NONE | absent | The magnification while the player holds the use button and a sensor is on. |

## $.Crew.Camera.Switch: picture switch

The short dark moment when the picture changes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Out | number 0..2 | SECONDS | 0.04 | The time in which the picture becomes dark. |
| Black | number 0..2 | SECONDS | 0.04 | How long the picture stays dark. |
| In | number 0..2 | SECONDS | 0.1 | The time in which the new picture appears. |
| Depth | number 0..1 | NONE | 0.6 | How dark the picture becomes. 1 is black. |
| Sound | string | NONE | "" | The sound when the picture changes. |
| ThermalSound | string | NONE | "" | The sound when the picture changes to thermal. |

## $.Crew.Devices[]: receiver

A receiver or a different device on the craft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Device | device id or a block with From | NONE | required | The id of the device. |
| Channel | integer 0..8 | NONE | 0 | The channel of the receiver. If it is absent, the channel of the craft applies. |
| DropsAtTerminal | boolean | NONE | false | If true, the craft does not use this receiver in its terminal dive. |
| Bone | model bone | NONE | absent | The bone of the antenna. The game measures the link at this bone. |

## $.Crew.Seats[]: seat

One seat of a craft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the seat, in the form [a-z][a-z0-9_]{0,23}. Two seats cannot have the same id. |
| Access | remote, aboard | NONE | "aboard" | "aboard" is a seat in or on the craft. "remote" is a player who controls the craft from a distance. |
| Bone | model bone | NONE | "" | The bone of the seat. Its pivot is the hip of the player. An aboard seat must have one. |
| Exit | model bone | NONE | "" | The bone where the feet of the player are after the exit. If it is empty, the feet are below the hip. |
| Interact | zone id or list of zone ids | NONE | [] | The ids of the places whose menus let a player take this seat. If a place has more than one seat, it fills them in order. |
| Label | text string or language map | NONE | absent | The name of the seat that the player sees. If the key is absent, it is the id. |
| Drive | boolean | NONE | false | The player in this seat drives the craft. Only one seat can have it. |
| Mounts | list of mount id | NONE | [] | The ids of the mounts that the player in this seat fires. |
| Lay | block Lay | NONE | absent | The turning part that the player in this seat aims. |
| Actions | list of string | NONE | [] | The ids of the key actions that the player in this seat can use. |
| Camera | block camera | NONE | absent | The camera of this seat. |
| HideBones | list of model bone | NONE | [] | The bones that the player in this seat does not see in first person. |
| Visible | boolean | NONE | false | Other players see the player in this seat. |
| Eye | craft, own, head, cockpit | NONE | "craft" | Whose eye the player uses: "craft" is the camera of the seat, "own" is the head of the player, "head" is the posed head. "cockpit" is the camera of the seat at the head of the player. Worn night vision goggles work with "own", "head" and "cockpit". |
| Group | string | NONE | "" | The id of a group in Body.Collision. A hit reaches the player only through its bone. If it is empty, a hit does not reach the player. |
| Enclosed | boolean | NONE | false | Sounds from outside are quieter for the player in this seat. |
| EnclosedGain | number | NONE | 0.35 | Multiplies the volume of the sounds from outside, from 0 to 1. It needs Enclosed. |
| EnclosedHighGain | number | NONE | 1.0 | Multiplies the high tones of the sounds from outside, from 0 to 1. 1 keeps them. It needs Enclosed. |
| Inventory | boolean | NONE | false | The player in this seat can open the inventory. |
| OnDestroyed | eject, kill, fall | NONE | "eject" | What happens to the player when the craft is destroyed: "eject" throws the player out with EjectDamage, "kill" kills the player. "fall" keeps the player in a craft that falls. The player can leave it. On the ground it is "eject". |
| EjectDamage | number | NONE | 0.0 | The damage to the player at an eject. It must not be less than 0. |
| ImpactSpeed | number | BLOCKS_PER_SECOND | 0.0 | A change of speed larger than this in one tick hurts the player. It must not be less than 0. 0 turns this off. |
| CrewMassKg | number | KG | 80.0 | The mass that the player adds to the craft at this seat. It must not be less than 0. |
| ExitOpens | string | NONE | "" | The id of the mechanism that opens when the player leaves the seat. If it is empty, nothing opens. |
| ExitDuration | number 0.0..600.0 | SECONDS | absent | How long the exit takes. If the key is absent, it is ExitDuration of Crew.Session. |
| EyeOffset | vector [x,y,z] | PIXELS | [0.0,0.0,0.0] | Moves the eye of the player along the axes of the seat bone. |
| Scale | number | NONE | 1.0 | Multiplies the size of the player in this seat. |
| Limbs | block limbs | NONE | {} | What the hands and feet of the player hold, and how a hand moves to a control. |

## $.Crew.Seats[].Lay: lay

The bones that show where the player in the seat aims.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| YawBone | model bone | NONE | absent | The bone that turns with the yaw axis. |
| PitchBone | model bone | NONE | absent | The bone that turns with the pitch axis. |

## $.Crew.Seats[].Camera: camera

Where the eye is, how it moves and what the player sees.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | "camera" | The bone of the eye. |
| Mount | mount id | NONE | "" | How the camera moves: bolted, stabilized or turret. If it is empty, the engine selects it. An unknown id is bolted. |
| OperatorTilt | boolean | NONE | false | The camera angle setting of the player tilts the camera. |
| Gimbal | boolean | NONE | false | The camera keeps the horizon level. It turns with the yaw of the craft, but not with its pitch and roll. |
| GimbalLimits | block gimbal limits | NONE | {} | How far a camera or a seeker that turns by itself can turn. |
| Tilt | block gimbal limits | NONE | {"PitchUp":35.0} | How far the player can tilt this camera. |
| FreeLook | boolean | NONE | false | While the player holds the free look key, the mouse turns the camera around the craft. |
| Chase | block camera chase | NONE | {} | The camera behind the craft in third person. |
| Views | list of view ids: first, chase, front, none twice | NONE | ["first","chase","front"] | The views that the camera key selects, in order. The first one is used at the start. |
| FieldOfView | number 0.0..180.0 | DEGREES | absent | The horizontal field of view. 0 uses the setting of the player. If the key is absent, a seat uses the game setting and other cameras use 70. |
| Interface | interface id or a block with From | NONE | "" | The interface on the picture. If it is empty, there is none. |
| Lens | block Lens | NONE | absent | The lens or eyepiece through which the player looks. |
| Aspect | [width, height], both above 0 | NONE | [0.0,1.0] | The width of the picture divided by its height. 0 fills the window. |
| OpticalZoom | boolean | NONE | false | The mouse wheel changes the zoom without stops. |
| Zoom | list of zoom stops | NONE | [1.0,3.0,7.0] | The zoom stops, from the lowest to the highest. |
| ZoomBlur | number 0.0..16.0 | NONE | 0.0 | More blur in the thermal picture at the highest zoom stop. 0 adds none. |
| AimZoom | number 1.0..16.0 | NONE | 1.0 | The magnification while the player holds the use button. 1 turns it off. |
| Aim | number 0.01..5.0 | SECONDS | 0.15 | The time to raise the eye to the sight, and to lower it. |
| AimEase | ease: linear, smooth, in, out or inout | NONE | "smooth" | How the speed of that movement changes. |
| FullResolution | boolean | NONE | absent | Draws the picture at the full resolution of the window. |
| HidesPropellers | boolean | NONE | absent | The player who controls the craft does not see its propellers. |
| HidesAirframe | boolean | NONE | false | The player who controls the craft does not see the craft in first person. |
| Feed | string | NONE | "" | The id of the receiver that gets the picture. If it is empty, the first receiver gets it. |
| Sensors | block camera sensors | NONE | {"Availability":"off"} | The sensors of the camera, for example thermal. |
| Switch | block picture switch | NONE | {} | The short dark moment when the picture changes. |

## $.Crew.Seats[].Camera.GimbalLimits: gimbal limits

How far the camera can turn from its centre.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| YawLeft | number 0.0..180.0 | DEGREES | 180.0 | The largest angle to the left. |
| YawRight | number 0.0..180.0 | DEGREES | 180.0 | The largest angle to the right. |
| PitchUp | number 0.0..90.0 | DEGREES | 90.0 | The largest angle up. |
| PitchDown | number 0.0..90.0 | DEGREES | 90.0 | The largest angle down. |

## $.Crew.Seats[].Camera.Tilt: gimbal limits

How far the camera can turn from its centre.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| YawLeft | number 0.0..180.0 | DEGREES | 180.0 | The largest angle to the left. |
| YawRight | number 0.0..180.0 | DEGREES | 180.0 | The largest angle to the right. |
| PitchUp | number 0.0..90.0 | DEGREES | 90.0 | The largest angle up. |
| PitchDown | number 0.0..90.0 | DEGREES | 90.0 | The largest angle down. |

## $.Crew.Seats[].Camera.Chase: camera chase

The camera behind the craft in third person (F5).

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | "" | The bone that the camera turns around. If it is empty, the camera turns around the centre of the craft. |
| Distance | number 1.0..64.0 | BLOCKS | 4.0 | How far the camera is behind that point. |
| Pitch | number -80.0..85.0 | DEGREES | 15.0 | How far the camera is above that point, as an angle. The camera looks down by the same angle. |
| FollowPitch | boolean | NONE | false | The camera also follows the pitch of the usual view. |
| Side | number -16.0..16.0 | BLOCKS | 0.0 | Moves the camera to the right. |
| Up | number -16.0..16.0 | BLOCKS | 0.0 | Moves the camera up. |
| Orbit | chase orbit: key or mouse | NONE | "key" | How the player turns the camera: "key" while the free look key is held, "mouse" at all times. |

## $.Crew.Seats[].Camera.Lens: lens

The lens of a sight or a camera.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Ocular | model bone | NONE | absent | The model bone of the glass at the eye. Use Ocular or Oculars, not both. |
| Oculars | list of model bone | NONE | absent | The model bones of the glasses at the eyes, one for each glass plate. |
| Objective | model bone | NONE | "" | The model bone of the front glass. |
| ObjectiveSize | number 1.0..120.0 | MILLIMETRES | 24.0 | The diameter of the front glass. It sets the size of the exit pupil. |
| EyeRelief | number 0.0..1.0 | BLOCKS | 0.0 | The distance from the eye to the glass. 0 uses the distance of the aim. |
| EyePupil | number 1.0..20.0 | MILLIMETRES | 6.0 | The diameter of the pupil of the eye. ExitPupil uses it. |
| Reticle | string | NONE | "" | The texture of the reticle. If it is empty, there is no texture. |
| Plane | plane | NONE | "SFP" | FFP: the reticle grows with the zoom. SFP: the reticle keeps its size. |
| ReticleZoom | number 0.0..64.0 | NONE | 0.0 | The zoom at which an FFP reticle has its true size. 0 uses the first zoom of the aim. |
| Distortion | number 0.0..0.5 | NONE | 0.06 | The barrel distortion at the rim, at a zoom of 4. It grows with the zoom. |
| Aberration | number 0.0..5.0 | PERCENT | 0.4 | The colour fringe at the rim, at a zoom of 4. It grows with the zoom. |
| Shape | shape | NONE | "ROUND" | The outline of the picture: ROUND is a circle, GLASS is the outline of the glass. |
| ApparentFieldOfView | number 0.0..90.0 | DEGREES | 0.0 | The angle of the picture that the eye sees. 0 calculates it from the glass and FieldStop. |
| FieldStop | number 0.3..1.0 | NONE | 0.9 | The share of the glass radius that the picture fills, if ApparentFieldOfView is 0. |
| Window | boolean | NONE | false | If true, the outline of the glass limits the picture, and there is no dark tube around it. |
| ExitPupil | boolean | NONE | true | If true, the picture becomes dark when the eye is not on the axis of the lens. |
| ReticleBlend | reticle blend | NONE | "COVER" | COVER draws the reticle over the picture. LIGHT adds the reticle to the picture as light. |
| PictureMargin | number 1.0..3.0 | NONE | 1.05 | The field of the second picture, as a factor of the field that the player sees. |
| SensorSize | integer 0..2048 | PIXELS | 0 | The largest height of the second picture. The glass then shows its separate pixels. 0 has no limit. |
| Display | boolean | NONE | false | If true, the glass is a screen. It shows where the device points, not where the eye looks through it. |
| DisplayFollow | number 0.0..1.0 | SHARE | 1.0 | The share of the turn of the device that the picture of a Display follows. |
| Picture | boolean | NONE | true | If true, the glass shows a second picture. If false, it shows the world behind it. |
| Idle | idle | NONE | "MODEL" | What the glass shows while the player does not aim. NONE: nothing. MODEL: its texture. GLASS: the world. TUBE: the inside of the tube. |
| TubeColor | colour "#RRGGBB" | NONE | "#121212" | The colour of the inside of the tube, if Idle is TUBE. |
| Vignette | number 0.0..1.0 | SHARE | 0.15 | The darkness at the rim, at a zoom of 4. 1 is black. |
| VignetteFrom | number 0.0..0.99 | SHARE | 0.6 | The share of the radius at which the dark rim starts. |
| VignetteGrowth | number 0.0..2.0 | NONE | 0.5 | How quickly the dark rim grows with the zoom. 0 keeps it the same. |
| GlassTint | list of 3 numbers 0.0..1.0 | NONE | [0.02,0.01,0.035] | The red, green and blue light that the coating adds at one side of the glass. |
| GlassTintFar | list of 3 numbers 0.0..1.0 | NONE | [0.008,0.025,0.02] | The red, green and blue light that the coating adds at the opposite side of the glass. |
| Glint | number 0.0..1.0 | SHARE | 0.04 | The strength of the highlight on the glass. |
| GlintAt | list of 2 numbers -2.0..2.0 | NONE | [-0.45,0.5] | The [x, y] position of the highlight. The rim of the glass is at 1. |
| GlintRadius | number 0.01..4.0 | NONE | 0.45 | The radius of the highlight. The radius of the glass is 1. |
| Absorb | number 0.0..1.0 | SHARE | 0.0 | The share of the light of the world that the glass absorbs, if Picture is false. |
| Transmit | list of 3 numbers 0.0..1.0 | NONE | [1.0,1.0,1.0] | The share of red, green and blue light that passes through the glass. |
| Dot | block dot | NONE | absent | The reticle that the lens draws. If it is absent, only the texture of Reticle shows. |

## $.Crew.Seats[].Camera.Lens.Dot: dot

The reticle that the lens draws: a dot, a ring and marks.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number | DEGREES | 0.016666666666666666 | The diameter of the dot. 0 draws no dot. |
| Color | colour "#RRGGBB" | NONE | "#FF1E0F" | The colour of the reticle. |
| Brightness | number 0.0..4.0 | NONE | 1.0 | The brightness of the reticle. |
| GlowAngle | number | DEGREES | 0.16666666666666666 | The radius of the glow around the lines. |
| Glow | number 0.0..2.0 | NONE | 0.45 | The strength of the glow, as a factor of the light of the reticle. |
| MinSize | number 0.0..16.0 | PIXELS | 0.9 | The smallest radius of the dot and the smallest width of a line on the screen. |
| GlowMin | number 0.0..64.0 | PIXELS | 4.0 | The smallest radius of the glow on the screen. |
| GlowShape | list of 4 numbers 0.0..1000.0 | NONE | [0.7,3.0,0.3,25.0] | The shape of the glow, as [a, b, c, d]. At q glow radii, the glow is a * exp(-b q^2) + c / (1 + d q^2). |
| Centre | list of 3 numbers 0.0..1.0 | NONE | [0.15,0.08,0.05] | The red, green and blue light that a bright line has in its middle. |
| Ring | block ring | NONE | absent | The ring around the dot. If it is absent, there is no ring. |
| Edge | list of 3 numbers 0.0..60.0 | NONE | [0.0,0.0,1.0] | The outline of each line, as [width in minutes of angle, opacity, brightness]. A width of 0 draws no outline. |
| Levels | list of [light, factor] | NONE | [] | The brightness factor by the light of the world behind the sight. Each step is [light 0 to 1, factor]. An empty list always uses Brightness. |
| Shade | list of 2 numbers 0.0..60.0 | NONE | [0.0,0.0] | The shade of the world under the lines, as [width in minutes of angle, strength]. 0 makes no shade. |
| Opacity | number 0.0..1.0 | SHARE | 1.0 | How much of the world the lines cover. |
| Under | list of 3 numbers 0.0..1.0 | NONE | [1.0,1.0,1.0] | The share of the red, green and blue light of the world that stays under the lines. |
| Marks | block marks | NONE | absent | The marks of the reticle. If they are absent, there are no marks. |

## $.Crew.Seats[].Camera.Lens.Dot.Ring: ring

A ring around the dot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number | DEGREES | required | The diameter of the ring. |
| Width | number | DEGREES | 0.020000000794728596 | The width of the line of the ring. |
| Marks | 0 or 4 | NONE | 0 | The number of tick marks. The marks are at 12, 3, 6 and 9 o'clock. |
| TickAngle | number | DEGREES | 0.17333332697550455 | The length of a tick mark. |
| TickWidth | number | DEGREES | 0.022000000874201456 | The width of a tick mark. |
| GapAngle | number | DEGREES | 0.0 | The gap that the ring leaves around each tick mark. 0 makes no gap. |

## $.Crew.Seats[].Camera.Lens.Dot.Marks: marks

A reticle that is made of marks.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Unit | unit | NONE | "MOA" | The unit of all lengths in the marks: MOA is minutes of angle, MIL is milliradians. |
| Fit | block fit | NONE | absent | The zoom at which the marks fit the field stop. If it is absent, the marks show true angles. |
| Width | number 0.001..100.0 | NONE | 1.0 | The width of each line that has no Width of its own. |
| Extent | number 0.0..2000.0 | NONE | 0.0 | The distance from the centre to the side of the drawn area. 0 fits the area to the marks. |
| Reach | number 0.01..100.0 | NONE | 2.0 | The distance from a mark at which its glow and its outline stop. |
| Rows | list of block mark | NONE | required | The marks of the reticle. |
| Rangefinder | block rangefinder | NONE | absent | The range display. If it is absent, the sight does not read the range. |

## $.Crew.Seats[].Camera.Lens.Dot.Marks.Fit: fit

How the marks fit the field stop.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Zoom | number 1.0..64.0 | NONE | required | The zoom at which the field stop has the radius of Units. |
| Units | number 0.001..10000.0 | NONE | required | The radius of the field stop at this zoom, in the units of the marks. |

## $.Crew.Seats[].Camera.Lens.Dot.Marks.Rows[]: mark

One mark of a reticle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Shape | mark kind | NONE | required | The shape of the mark: LINE, DOT, RING, POLY, TEXT, PATH or ARC. |
| Start | [x, y] or angle | NONE | absent | The start point of a LINE, or the start angle of an ARC in degrees. |
| End | [x, y] or angle | NONE | absent | The end point of a LINE, or the end angle of an ARC in degrees. The end angle is larger than the start angle. |
| At | [x, y] | NONE | absent | The centre of a DOT, a RING or an ARC, or the position of a TEXT. If it is absent, a RING or an ARC is at the centre of the sight. |
| Size | number 0.001..1000.0 | NONE | absent | The diameter of a DOT, a RING or an ARC, or the height of a TEXT. |
| Width | number 0.001..100.0 | NONE | absent | The width of the line. If it is absent, the mark uses the Width of the reticle. |
| Points | list of [x, y] | NONE | [] | The points of a POLY or a PATH. A POLY has 3 or more points, and a PATH has 2 or more. |
| Closed | boolean | NONE | false | If true, the last point of a PATH connects to the first point. |
| Text | string | NONE | absent | The characters of a TEXT. {n} is replaced by Number, and {range} by the reading of the rangefinder. |
| Align | align | NONE | "CENTRE" | The part of the text that is at At: LEFT, CENTRE or RIGHT. |
| Number | [first, step] | NONE | absent | The number for {n} in the first copy, and the step from copy to copy. |
| Repeat | list of up to 2 steps | NONE | [] | The copies of the mark. Two steps make a grid. |
| Mirror | mirror | NONE | "NONE" | The mirrored copies of the mark. X copies it to the opposite side, Y copies it up or down, and XY does both. NONE makes no copy. |
| Origin | origin | NONE | absent | The place of a rangefinder mark: CENTRE is the sight line, IMPACT is where the round arrives. If it is absent, a mark with a Range uses IMPACT. |
| Range | number 0.001..100000.0 | NONE | absent | The range that an IMPACT mark shows, in the Unit of the rangefinder. If it is absent, the mark uses the reading. |
| Lit | boolean | NONE | absent | If true, a rangefinder mark is light. If it is absent, only a mark without a Range is light. |

## $.Crew.Seats[].Camera.Lens.Dot.Marks.Rows[].Repeat[]: repeat step

A series of copies of a mark.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Count | integer 1..20000 | NONE | required | The number of marks in the series. The first mark is the original. |
| Step | list of 2 numbers -1000.0..1000.0 | NONE | required | The [x, y] distance from one mark to the next, in the units of the marks. |

## $.Crew.Seats[].Camera.Lens.Dot.Marks.Rangefinder: rangefinder

The range display of the sight.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Hold | number 0.05..5.0 | SECONDS | 0.5 | How long the sight must stay on one range before it shows a reading. |
| Steady | number 0.0..0.5 | SHARE | 0.05 | The largest range change that does not start Hold again, as a share of the range. A change of 1 block never starts it again. |
| Reach | number 10.0..4000.0 | BLOCKS | 1000.0 | The longest range that the sight reads. |
| Unit | unit | NONE | "M" | The unit of the reading and of each Range: M is metres, YD is yards. |
| Color | colour "#RRGGBB" | NONE | "#FFFFFF" | The colour of the light of the display. |
| Glow | number 0.0..2.0 | NONE | 0.5 | The strength of the glow around the lit marks. |
| Rows | list of block mark | NONE | required | The marks that the display adds to the reticle. |

## $.Crew.Seats[].Camera.Lens.Dot.Marks.Rangefinder.Rows[]: mark

One mark of a reticle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Shape | mark kind | NONE | required | The shape of the mark: LINE, DOT, RING, POLY, TEXT, PATH or ARC. |
| Start | [x, y] or angle | NONE | absent | The start point of a LINE, or the start angle of an ARC in degrees. |
| End | [x, y] or angle | NONE | absent | The end point of a LINE, or the end angle of an ARC in degrees. The end angle is larger than the start angle. |
| At | [x, y] | NONE | absent | The centre of a DOT, a RING or an ARC, or the position of a TEXT. If it is absent, a RING or an ARC is at the centre of the sight. |
| Size | number 0.001..1000.0 | NONE | absent | The diameter of a DOT, a RING or an ARC, or the height of a TEXT. |
| Width | number 0.001..100.0 | NONE | absent | The width of the line. If it is absent, the mark uses the Width of the reticle. |
| Points | list of [x, y] | NONE | [] | The points of a POLY or a PATH. A POLY has 3 or more points, and a PATH has 2 or more. |
| Closed | boolean | NONE | false | If true, the last point of a PATH connects to the first point. |
| Text | string | NONE | absent | The characters of a TEXT. {n} is replaced by Number, and {range} by the reading of the rangefinder. |
| Align | align | NONE | "CENTRE" | The part of the text that is at At: LEFT, CENTRE or RIGHT. |
| Number | [first, step] | NONE | absent | The number for {n} in the first copy, and the step from copy to copy. |
| Repeat | list of up to 2 steps | NONE | [] | The copies of the mark. Two steps make a grid. |
| Mirror | mirror | NONE | "NONE" | The mirrored copies of the mark. X copies it to the opposite side, Y copies it up or down, and XY does both. NONE makes no copy. |
| Origin | origin | NONE | absent | The place of a rangefinder mark: CENTRE is the sight line, IMPACT is where the round arrives. If it is absent, a mark with a Range uses IMPACT. |
| Range | number 0.001..100000.0 | NONE | absent | The range that an IMPACT mark shows, in the Unit of the rangefinder. If it is absent, the mark uses the reading. |
| Lit | boolean | NONE | absent | If true, a rangefinder mark is light. If it is absent, only a mark without a Range is light. |

## $.Crew.Seats[].Camera.Lens.Dot.Marks.Rangefinder.Rows[].Repeat[]: repeat step

A series of copies of a mark.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Count | integer 1..20000 | NONE | required | The number of marks in the series. The first mark is the original. |
| Step | list of 2 numbers -1000.0..1000.0 | NONE | required | The [x, y] distance from one mark to the next, in the units of the marks. |

## $.Crew.Seats[].Camera.Sensors: camera sensors

The sensors of a camera or a sight, for example thermal.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Availability | sensor availability: off, toggle or only | NONE | required | "off" has no sensor, "toggle" lets the player switch it, "only" always shows it. |
| Ids | list of sensor preset ids | NONE | ["mcs:thermal"] | The ids of the sensor presets. |
| Zoom | list of zoom stops | NONE | absent | The zoom stops while a sensor is on. If the key is absent, the stops of the camera are used. |
| AimZoom | number 1.0..16.0 | NONE | absent | The magnification while the player holds the use button and a sensor is on. |

## $.Crew.Seats[].Camera.Switch: picture switch

The short dark moment when the picture changes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Out | number 0..2 | SECONDS | 0.04 | The time in which the picture becomes dark. |
| Black | number 0..2 | SECONDS | 0.04 | How long the picture stays dark. |
| In | number 0..2 | SECONDS | 0.1 | The time in which the new picture appears. |
| Depth | number 0..1 | NONE | 0.6 | How dark the picture becomes. 1 is black. |
| Sound | string | NONE | "" | The sound when the picture changes. |
| ThermalSound | string | NONE | "" | The sound when the picture changes to thermal. |

## $.Crew.Seats[].Limbs: limbs

What the hands and feet of a player in a seat hold.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | string | NONE | absent | The preset to start from, a file in presets/limbs. The other keys here replace its keys. |
| Holds | map of limb name to hold | NONE | {} | What each limb holds. An absent limb holds nothing. |
| Rim | block rim | NONE | absent | A wheel that two hands hold. |
| Reach | block reach | NONE | {} | How a hand moves to a control. |

## $.Crew.Seats[].Limbs.Holds: limb holds

What each limb holds.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| left_arm | hold | NONE | absent | What the left arm holds. |
| right_arm | hold | NONE | absent | What the right arm holds. |
| left_leg | hold | NONE | absent | What the left leg holds. |
| right_leg | hold | NONE | absent | What the right leg holds. |

## $.Crew.Seats[].Limbs.Holds.left_arm: limb hold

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

## $.Crew.Seats[].Limbs.Holds.right_arm: limb hold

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

## $.Crew.Seats[].Limbs.Holds.left_leg: limb hold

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

## $.Crew.Seats[].Limbs.Holds.right_leg: limb hold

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

## $.Crew.Seats[].Limbs.Rim: rim

A wheel that two hands hold.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the wheel. The hands turn with it. |
| Hands | list of limb name: left_arm, right_arm, left_leg or right_leg | NONE | required | The two limbs on the wheel. Both must be in Holds. The game measures the turn at the first one. |
| Regrip | block regrip | NONE | {} | When and how a hand takes a new place on the wheel. |

## $.Crew.Seats[].Limbs.Rim.Regrip: regrip

When and how a hand takes a new place on a wheel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Up | number | DEGREES | 125.0 | A hand that the wheel moves up farther than this takes a new place. |
| Down | number | DEGREES | 45.0 | A hand that the wheel moves down farther than this takes a new place. |
| Duration | number | SECONDS | 0.3 | How long the hand is off the wheel. |
| Lift | number | PIXELS | 1.5 | How far the hand goes away from the wheel. |
| Centre | number | DEGREES | 10.0 | If the wheel is nearer to straight than this, a hand that is farther from its place than this goes back. 0 turns this off. |

## $.Crew.Seats[].Limbs.Reach: reach

How a hand moves to a control, uses it and comes back.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | string | NONE | absent | The preset to start from, a file in presets/reaches. The other keys here replace its keys. |
| OutDuration | number | SECONDS | 0.4 | The time to go to the control. It must not be less than 0. |
| HoldDuration | number | SECONDS | 0.5 | The time on the control. It must not be less than 0. |
| Back | number | SECONDS | 0.45 | The time to come back from the control. It must not be less than 0. The three times together must be more than 0. |
| TwistDuration | number | SECONDS | 0.12 | The time to turn the hand on the control, and also the time to turn it back. It must not be less than 0. |
| ArcShare | number | NONE | 0.3 | How much the path of the hand bends toward the shoulder, as a part of its length. It must not be less than 0. |
| Arc | number | PIXELS | 4.0 | The largest bend of the path. It must not be less than 0. |
| Depth | number | PIXELS | 0.5 | How far the hand goes into the control. |
| Slide | number | PIXELS | 5.0 | How far the shoulder can move. It must not be less than 0. |
| TwistAngle | number | DEGREES | 0.0 | How far the hand turns on the control, for example with a key. |
| Push | number | PIXELS | 0.0 | How far the hand pushes a button in. It must not be less than 0. |

## $.Link: object link

The loaded chunks, the radar and the detector.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ChunkRadius | integer 0..8 | CHUNKS | absent | How many chunks around the object stay loaded. If the key is absent, only a gun or a radar keeps chunks loaded. |
| CrossSection | number 1.0E-5..10000 | SQUARE_METRES | absent | How large the object is for a radar, in square metres. If the key is absent, it comes from the size of the object. |
| Metal | number 0.0..1.0 | SHARE | 0.0 | How much metal a detector feels in the object, from 0 (none) to 1. |

## $.Weapons: object weapons

The mounts and the fire control.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Attack | list of use rows | NONE | absent | What a left click does. If the key is absent, it is mcs:attack_object. An empty list does nothing. |
| FireControl | block FireControl | NONE | absent | How the turret and the gun aim. |
| Mounts | list of mounts | NONE | [] | The mounts of the object. A mount holds a gun or a launcher. |

## $.Weapons.Attack: attack preset

A list of rows that say what a left click does.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Attack | list of row object or preset id | NONE | required | The rows and the ids of presets, in order. The game uses the first row that agrees with the click. |

## $.Weapons.Attack.Attack[]: use rule

What a click does. The game uses the first row whose Sneak, Empty, Item and When all agree.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sneak | boolean | NONE | absent | If it is true, the player must sneak. If it is false, the player must not sneak. If the key is absent, both are correct. |
| Empty | boolean | NONE | false | The hand must be empty. Do not use it with Item. |
| Item | block item match | NONE | absent | The item that must be in the hand. |
| When | condition object | NONE | {} | The condition for the row. If the key is absent, it is always true. |
| Does | list of effects | NONE | required | What the row does, in order. |

## $.Weapons.Attack.Attack[].Item: item match

Which item is necessary. Write only one of the keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Item | string | NONE | absent | The id of the item. |
| Category | string | NONE | absent | The category of a pack item. |
| Device | device id | NONE | absent | The id of a device. |
| Tool | string | NONE | absent | The id of a tool. |

## $.Weapons.FireControl: FireControl

The fire control of one mount, which aims and fires it at a target.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Mount | mount id | NONE | required | The id of the mount. |
| TurretBone | model bone | NONE | absent | The bone that turns to the left and to the right to aim. |
| GunBone | model bone | NONE | absent | The bone that turns up and down to aim. |
| SightBone | model bone | NONE | absent | The bone of the sight that turns to the left and to the right to the target. |
| SightPitchBone | model bone | NONE | absent | The bone of the sight that turns up and down to the target. |
| Standoff | number 0..1000 | BLOCKS | 8.0 | The distance before the target at which an airburst round explodes. |
| StandoffStep | number 0..100 | BLOCKS | 0.0 | The distance between the explosions of two rounds in a salvo. |
| LayTolerance | number 0.01..45 | DEGREES | 1.0 | The largest error of the aim at which the gun fires. |
| FieldOfView | number 0.1..180 | DEGREES | 6.0 | The full angle in which the sight finds a target. |
| Range | number 1..100000 | BLOCKS | 3500.0 | The largest distance at which the sight finds a target. |
| Coast | number 0..60 | SECONDS | 2.0 | How long the fire control keeps a target that it does not see. |
| RangeError | number 0..100 | BLOCKS | 0.1 | The error of the distance to the target (one standard deviation). |
| AngleError | number 0..5.729577951308232 | DEGREES | 0.0 | The error of the direction to the target (one standard deviation). |
| MeasuresWind | boolean | NONE | true | If true, the computer measures the wind at the gun and turns the aim against the drift. |
| MeasuresMuzzleVelocity | boolean | NONE | true | If true, the fuze time uses the measured speed of each round. If false, it uses the nominal speed, and the explosions spread more. |
| Salvos | list of number or "hold" | NONE | [] | The number of rounds that a player can select for one target. hold fires for as long as the order lasts. If it is empty, Burst applies. |
| Engage | engage rule | NONE | absent | When the gun fires without an order, for example never, any, craft or hostile. If it is absent, it does not. |
| Suppress | block Suppress | NONE | {} | How the gun fires at an area, and the limits of an order. |
| MinSize | number 0..1000 | BLOCKS | 0.0 | The size of the smallest target at which the gun fires without an order. 0 has no limit. |

## $.Weapons.FireControl.Suppress: Suppress

How the gun fires at an area. A block with only Order or HoldMaxRounds gives the gun no area orders.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bursts | number or [min, max] | NONE | absent | The number of bursts for one order, or the smallest and the largest number. If it is absent, it is 2 to 3. |
| Rounds | number or [min, max] | NONE | absent | The number of rounds in one burst, or the smallest and the largest number. If it is absent, it is 1. |
| Pause | number or [min, max] | SECONDS | absent | The time between two bursts, or the shortest and the longest time. If it is absent, it is 1.5 to 3. |
| Spread | number 0..11.459155902616464 | DEGREES | absent | The error of the aim (one standard deviation). If it is absent, it is 0.46. |
| Order | number 0..600 | SECONDS | absent | How long the automatic fire waits for a shot before it stops the order. If it is absent, it is 10. 0 has no limit. |
| HoldMaxRounds | integer 1..1000 | NONE | absent | The largest number of rounds for one order with the salvo hold. If it is absent, it is 48. |

## $.Weapons.Mounts[]: Mount

A weapon or a place for rounds on a craft or an object.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the mount. It occurs only one time in the craft. |
| Projectile | projectile id or a block with From, or a list of them | NONE | required | The ids of the rounds that the mount accepts. The first is the default. |
| Points | list of block Mount point | NONE | required | The points of the mount that hold the rounds, in the order of the release. |
| Release | release id | NONE | absent | How a round leaves the mount. If it is absent, the setting of the craft applies. |
| Settings | object | NONE | absent | The settings of a behaviour of an add-on. The mod of the behaviour declares the keys. This key is permitted only beside the id of an add-on, for example mymod:nova. |
| Groups | list of block Mount group | NONE | [] | The groups of points that a player installs and removes together. |
| Installable | boolean | NONE | absent | If true, a player can install and remove the mount. If it is absent, this is possible only with Groups. |
| InstallItem | item id | NONE | absent | The item that installs the mount. |
| Model | block part model | NONE | absent | The model of the mount and its texture. |
| Attach | block Attach | NONE | absent | The position of the model on the craft. |
| Cues | mount cues | NONE | [] | The sounds and the particles of the mount. |
| Launch | block Launch | NONE | absent | How the mount fires its rounds. If it is absent, each round uses its own Launch. |
| RateOfFire | number 0.0..36000.0 | RPM | absent | The number of rounds for each minute. If it is absent, it is 300. |
| Burst | integer 1..1000 | NONE | absent | The number of rounds for one press of the trigger. If it is absent, it is 1. |
| When | condition | NONE | absent | The mount can fire only while this condition is true. |
| FireOrder | first or cycle | NONE | "first" | first: the first loaded point fires. cycle: the points fire in turn. |
| Eject | ejection block | NONE | absent | The case that the mount throws out at each shot. If it is absent, there is none. |
| Heat | block Heat | NONE | absent | How the barrel becomes hot. If it is absent, it does not. |
| SpinUp | number 0.0..600.0 | SECONDS | 0.0 | The time in which the barrels reach the full rate of fire. |
| SpinDown | number 0.0..600.0 | SECONDS | 0.0 | The time that the barrels need to stop. |
| Loadout | string | NONE | absent | The id of the round that a new craft from the map editor has in this mount. If it is absent, the mount is empty. |
| Device | device id or a block with From | NONE | absent | The id of the device that the craft has while the mount is installed. |
| Trigger | list of block Trigger | NONE | [] | How many rounds one press of the trigger fires, by condition. The first row that applies is used. |
| ShowLoaded | boolean | NONE | absent | If true, a loaded point draws the model of its round at its Attach. If it is absent, a craft draws it and a hand weapon does not. |

## $.Weapons.Mounts[].Points[]: Mount point

One place on the mount that holds a round or a magazine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the point. |
| Attach | block Attach | NONE | required | The position of the round on the craft. |
| Projectile | projectile id or a block with From | NONE | absent | The id of the round for this point. If it is absent, the rounds of the mount apply. |
| FirePosition | model bone | NONE | absent | The bone from which the shot goes out. If it is absent, the bone of Attach applies. |
| Release | release id | NONE | absent | How a round leaves this point. If it is absent, the setting of the mount applies. |
| Settings | object | NONE | absent | The settings of a behaviour of an add-on. The mod of the behaviour declares the keys. This key is permitted only beside the id of an add-on, for example mymod:nova. |
| Magazine | block Magazine | NONE | absent | The magazine of the point. If it is absent, the point holds one round. |
| Load | string | NONE | absent | The id of the interaction zone at which a player loads the point. If it is absent, it is at the point, or in the loading window of the zone of its group. |
| Muzzles | list of model bones | NONE | [] | The bones from which the shots go out in turn. If it is empty, FirePosition applies. |

## $.Weapons.Mounts[].Points[].Attach: Attach

A place relative to a bone of the model.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone. |
| Offset | offset vector | PIXELS | [0.0,0.0,0.0] | Moves the thing from the bone. |
| Rotation | rotation vector | DEGREES | [0.0,0.0,0.0] | Turns the thing around the X, Y and Z axes. |
| Scale | number 0.01..100.0 | NONE | 1.0 | The scale. |

## $.Weapons.Mounts[].Points[].Magazine: Magazine

A magazine with a number of rounds.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Capacity | integer 1..255 | NONE | required | The largest number of rounds in the magazine. |
| Reload | block Reload | NONE | absent | How a player reloads the magazine. If it is absent, no key reloads it. |
| Slot | string | NONE | absent | The slot of the weapon that holds the magazine as an item. |
| Chamber | boolean | NONE | false | If true, the weapon holds one more round in its chamber. |
| Pick | fullest or first | NONE | "fullest" | The magazine that a reload takes: fullest has the most rounds, first is in the first slot. |
| Unloads | boolean | NONE | false | If true, a reload without a loaded magazine in the inventory removes the magazine and the round in the chamber. |

## $.Weapons.Mounts[].Points[].Magazine.Reload: Reload

How the magazine is reloaded.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Duration | number 0.05..600 | SECONDS | 2.0 | The time of a reload while the magazine still has rounds. |
| EmptyDuration | number 0.05..600 | SECONDS | absent | The time of a reload with an empty magazine. If it is absent, Duration and Variants apply. |
| Weight | number 0..1000 | NONE | 1.0 | How frequently the usual reload occurs, relative to Variants. |
| Variants | list of block Reload variant | NONE | [] | Other reloads that can replace the usual one. |
| Infinite | boolean | NONE | false | If true, the reload uses no rounds from the inventory. |
| RoundDuration | number 0..10 | SECONDS | 0.0 | The time that is added for each round. |
| Tail | number 0..10 | SECONDS | 0.0 | The time that the movement for one round continues after the round is in the magazine. |
| Aim | boolean | NONE | true | If true, a player can aim while the weapon reloads. |

## $.Weapons.Mounts[].Points[].Magazine.Reload.Variants[]: Reload variant

A different reload that can replace the usual one.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the reload. |
| Duration | number 0.05..600 | SECONDS | required | The time of the reload. |
| Weight | number 0..1000 | NONE | 1.0 | How frequently this reload occurs, relative to the others. |
| Twice | boolean | NONE | true | If true, this reload can occur two times in sequence. |
| When | condition | NONE | absent | The reload always occurs while this condition is true, and never by chance. |

## $.Weapons.Mounts[].Groups[]: Mount group

Points that a player installs and removes together.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the group. |
| Bone | model bone | NONE | absent | The bone at which a player installs the group. |
| TubeIds | list of string | NONE | required | The ids of the points in the group. |

## $.Weapons.Mounts[].Model: part model

The model of a part, its texture and the bones that are drawn.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| File | string | NONE | required | The model file, relative to the pack. |
| Texture | string | NONE | required | The texture file, relative to the pack. |
| Bone | model bone | NONE | "" | The game draws only this bone and its children. The part then has no collision shape from File. If the key is absent, all bones are drawn. |
| HideBones | list of model bone | NONE | [] | The game does not draw these bones and their children. The collision shape does not change. |
| Layers | list of block texture layer | NONE | [] | Textures that lie on the texture of the model, the first one lowest. Each one shows while its condition is true. At most 8. The conditions read the variables of the craft. |
| Decor | list of decor models | NONE | [] | Models that lie on this model, each with its own texture. At most 8. |

## $.Weapons.Mounts[].Model.Layers[]: texture layer

One texture that lies on the texture of a model.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the layer, in the form [a-z0-9_]+. Two layers cannot have the same id. |
| Texture | string | NONE | required | The texture file of the layer. Where it is clear, the texture below shows. |
| While | condition block | NONE | {} | The layer shows while this condition is true. If the key is absent, it always shows. |

## $.Weapons.Mounts[].Model.Decor[]: decor model

One model that lies on a model. It has no mass and no collision.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the row, in the form [a-z0-9_]+. Two rows cannot have the same id. |
| File | string | NONE | required | The model file, relative to the pack. |
| Texture | string | NONE | required | The texture file, relative to the pack. |
| Attach | block Attach | NONE | absent | The place on the model below. If the key is absent, it is the origin of that model. |
| While | condition block | NONE | {} | The model shows while this condition is true. If the key is absent, it always shows. |

## $.Weapons.Mounts[].Model.Decor[].Attach: Attach

A place relative to a bone of the model.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone. |
| Offset | offset vector | PIXELS | [0.0,0.0,0.0] | Moves the thing from the bone. |
| Rotation | rotation vector | DEGREES | [0.0,0.0,0.0] | Turns the thing around the X, Y and Z axes. |
| Scale | number 0.01..100.0 | NONE | 1.0 | The scale. |

## $.Weapons.Mounts[].Attach: Attach

A place relative to a bone of the model.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone. |
| Offset | offset vector | PIXELS | [0.0,0.0,0.0] | Moves the thing from the bone. |
| Rotation | rotation vector | DEGREES | [0.0,0.0,0.0] | Turns the thing around the X, Y and Z axes. |
| Scale | number 0.01..100.0 | NONE | 1.0 | The scale. |

## $.Weapons.Mounts[].Cues: Cues

The cues of one object.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Cues | list of block Cue | NONE | required | The cues, in order. |

## $.Weapons.Mounts[].Cues.Cues[]: Cue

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

## $.Weapons.Mounts[].Cues.Cues[].Particles[]: particle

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

## $.Weapons.Mounts[].Cues.Cues[].Sound: sound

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

## $.Weapons.Mounts[].Cues.Cues[].Sound.Layers[]: sound layer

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

## $.Weapons.Mounts[].Cues.Cues[].Sound.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Weapons.Mounts[].Cues.Cues[].Sound.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Weapons.Mounts[].Cues.Cues[].Sound.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Weapons.Mounts[].Cues.Cues[].Sound.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Weapons.Mounts[].Cues.Cues[].Sound.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot: pilot sound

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

## $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Layers[]: sound layer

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

## $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Weapons.Mounts[].Cues.Cues[].Sound.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Weapons.Mounts[].Cues.Cues[].Sound.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Weapons.Mounts[].Cues.Cues[].Shake[]: shake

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

## $.Weapons.Mounts[].Cues.Cues[].Shake[].Blur: shake blur

The blur of the screen during a shake.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Strength | number | PIXELS | absent | The strength of the blur. |
| Sharp | number | NONE | absent | The part of the screen that stays sharp. |
| Full | number | NONE | absent | The part of the screen where the blur is full. It must be larger than Sharp. |

## $.Weapons.Mounts[].Cues.Cues[].Shake[].Movement: shake movement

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

## $.Weapons.Mounts[].Cues.Cues[].Shake[].Falloff: shake falloff

How a shake becomes weak with the distance and with the sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Exponent | number | NONE | absent | How the shake becomes weak up to Radius. 1 is even. A higher value makes it weak sooner. |
| Inside | number | NONE | absent | Multiplies the shake for the player who controls the craft or sits in it. |
| Loudness | number | DECIBELS | absent | The level of the sound at which the shake has the strength of Scale. 0 ignores the sound. |
| Radius | number | BLOCKS | absent | The distance at which the shake ends. 0 shakes only the player who controls the craft. |
| Reach | number | NONE | absent | The part of the sound distance that replaces Radius, from 0 to 1. 0 uses Radius. |

## $.Weapons.Mounts[].Cues.Cues[].Glare: Glare

Makes the thermal picture dark for one frame.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Dim | number | NONE | required | How dark the picture is, above 0 and up to 1. 1 is black. |

## $.Weapons.Mounts[].Cues.Cues[].Light: Light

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

## $.Weapons.Mounts[].Cues.Cues[].Light.Cone: Cone

The cone of a spot light.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number above 0 up to 180 | DEGREES | required | The full angle of the cone. |
| Soft | number 0.0..1.0 | NONE | 0.25 | The part of the cone that becomes dark to its edge. |

## $.Weapons.Mounts[].Cues.Cues[].Light.Shape: Shape

The form of a light. Write only one of the keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Line | block Line | NONE | absent | The light is a line. |
| Rect | block Rect | NONE | absent | The light is a rectangle. |
| Solid | block Solid | NONE | absent | The light is a box. |

## $.Weapons.Mounts[].Cues.Cues[].Light.Shape.Line: Line

A line that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Length | number | PIXELS | required | The length of the line. |
| Width | number | PIXELS | required | The width of the line. |

## $.Weapons.Mounts[].Cues.Cues[].Light.Shape.Rect: Rect

A rectangle that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the rectangle. |
| Height | number | PIXELS | required | The height of the rectangle. |

## $.Weapons.Mounts[].Cues.Cues[].Light.Shape.Solid: Solid

A box that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the box. |
| Height | number | PIXELS | required | The height of the box. |
| Depth | number | PIXELS | required | The depth of the box. |

## $.Weapons.Mounts[].Cues.Cues[].Light.Profile: Profile

How the brightness changes with the distance and with the angle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Distance | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the lamp to Radius. |
| Angle | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the centre of the cone to its edge. |

## $.Weapons.Mounts[].Cues.Cues[].Light.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Weapons.Mounts[].Cues.Cues[].Light.Laser: Laser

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

## $.Weapons.Mounts[].Cues.Cues[].Light.Laser.Line: Line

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

## $.Weapons.Mounts[].Cues.Cues[].Light.Laser.Dot: Dot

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

## $.Weapons.Mounts[].Cues.Cues[].Emissive: Emissive

How the bones of the cue glow.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| On | number 0.0..1.0 | NONE | 1.0 | The brightness of the glow while the cue holds. |
| Off | number 0.0..1.0 | NONE | 0.0 | The brightness of the glow while the cue does not hold. |
| Texture | non-empty string | NONE | absent | The texture of the glow. If the key is absent, it is the texture of the model with _e at the end of its name. |
| Spread | block Spread | NONE | absent | How the glow becomes weak along the bones. If the key is absent, all of it has the same brightness. |
| Band | block Band | NONE | absent | How much of the glow the eye and night vision see. |

## $.Weapons.Mounts[].Cues.Cues[].Emissive.Spread: Spread

How the glow becomes weak along the bones.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Origin | model bone | NONE | absent | The bone where the glow is brightest. If the key is absent, it is the centre of the bones. |
| Falloff | number 0.0..1.0 | NONE | 0.38 | The part of the glow that is lost at the distance Reach. |
| Reach | number above 0 | PIXELS | absent | The distance for Falloff. If the key is absent, it is the farthest point of the bones. |

## $.Weapons.Mounts[].Cues.Cues[].Emissive.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Weapons.Mounts[].Cues.Cues[].Gain: Gain

A variable that changes the strength of a lamp, a glow or a sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Lag | number | SECONDS | 0.0 | The time in which the strength follows the variable. 0 follows it immediately. |
| Start | number | NONE | 0.0 | The value of the variable at which the strength is 0. |
| End | number | NONE | 1.0 | The value of the variable at which the strength is 1. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Weapons.Mounts[].Cues.Cues[].Heat: Heat

Colours the glow by its temperature.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Temperature | number | CELSIUS | 500.0 | The temperature at full strength. |

## $.Weapons.Mounts[].Cues.Cues[].Trail: Trail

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

## $.Weapons.Mounts[].Cues.Cues[].Clip: Clip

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

## $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[]: Hold

What the limbs hold from one moment of the clip.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| At | number | SECONDS | required | The moment in the clip. |
| Duration | number | SECONDS | absent | The time to go to the hold. If the key is absent, it is the time of the parts menu or of the seat. |
| left_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| left_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |

## $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].left_arm: limb hold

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

## $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].right_arm: limb hold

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

## $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].left_leg: limb hold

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

## $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].right_leg: limb hold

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

## $.Weapons.Mounts[].Cues.Cues[].Jolt[]: Jolt

A kick to a part that swings.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone to kick. It must have the motion "swing" and an Axis. |
| RotationRate | number | DEGREES_PER_SECOND | required | The speed of the kick. A positive value opens the hinge. |

## $.Weapons.Mounts[].Cues.Cues[].Impulse: Impulse

A short push that moves bones. A bone reads it in Drive as impulse:<Name>.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Name | non-empty string | NONE | required | The name of the impulse. It has the form of a variable name. |
| Value | number | NONE | 1.0 | The value at the start. It goes down to 0. |
| Duration | number | SECONDS | 0.3 | The time in which the value goes down to 0. |

## $.Weapons.Mounts[].Cues.Cues[].Throw: Throw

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

## $.Weapons.Mounts[].Cues.Cues[].Set: Set

Puts the rows of a craft cue set in the place of this row.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | non-empty string | NONE | required | The id of the cue set, a file in data/<pack>/cue_sets/. |

## $.Weapons.Mounts[].Launch: Launch

How the mount fires its rounds.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Energy | number 0.0..1.0E7 | NONE | required | The energy of a shot, in joules. With the mass of the round, it gives the speed. It replaces Launch.MuzzleVelocity of the round. |
| Recoil | number 0.0..1000000.0 | NONE | 0.0 | The recoil of a shot, in newton-seconds. With 0, the mass and the speed of the round give the recoil. |

## $.Weapons.Mounts[].Heat: Heat

How the barrel becomes hot and cold. The heat is from 0 to 1. At 1, the gun stops.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| PerShot | number 1.0E-4..1 | NONE | required | The heat that one shot adds. |
| CoolPerSecond | number 0..100 | PER_SECOND | required | The heat that the barrel loses in each second. |
| SlowFrom | number 0..1 | NONE | 0.5 | The heat above which the gun fires more slowly and less accurately. |
| MinRate | number 0.01..1 | NONE | 0.6 | The factor for the rate of fire at full heat. |
| Spread | number 1..100 | NONE | 2.0 | The factor for the dispersion at full heat. |
| Resume | number 0..0.99 | NONE | 0.3 | The heat at which the gun can fire again after a stop. |
| Barrel | non-empty label | NONE | absent | A name for the barrel. Mounts with the same name have the same heat. If it is absent, the mount has its own heat. |
| SpreadAngle | number 0..45 | DEGREES | 0.0 | The angle that full heat adds to the dispersion. |
| CoolTime | zero or 1..3600 | SECONDS | 0.0 | How slowly the barrel becomes cold. A higher value is slower. With 0, only CoolPerSecond applies. |

## $.Weapons.Mounts[].Trigger[]: Trigger

How many rounds one press of the trigger fires.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition | NONE | absent | The condition for this row. If it is absent, the row always applies. |
| Rounds | integer 0..1000 | NONE | required | The largest number of rounds for one press. 0 fires while you hold the trigger. |

## $.Use: object use

What a player can do with the object.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Functions | list of Type: launch, charge, or the id of an add-on | NONE | [] | What the object can do, for example launch a craft. |
| InteractZones | list of interact zones | NONE | [] | The places on the object that a player can click. |
| Repair | block repair | NONE | absent | What the wrench needs for a repair. |
| Rules | list of use rows | NONE | absent | What a right click does. If the key is absent, it is mcs:use_object. An empty list does nothing. |

## $.Use.Functions[][Type=launch]: launch

Pushes a craft off the rail of the object.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Accepts | list of platform id | NONE | [] | The ids of the craft that fit the rail. If the list is empty or has "*", each craft fits. |
| Seat | block Attach | NONE | required | Where the craft sits on the rail. |
| SeatOverrides | map of block Attach | NONE | {} | A different place for a craft id. |
| Rail | list of number | NONE | [0.0,0.2588,-0.9659] | The direction of the push along the axes of the model. |
| Acceleration | number 0..40000 | BLOCKS_PER_SECOND_SQUARED | 80.0 | How strongly the object pushes the craft. |
| Duration | number 0..10, rounded to a tick (1/20) | SECONDS | 0.5 | How long the push lasts. |
| Sound | string | NONE | "" | The sound at the start of the push. |
| PilotThrottle | number 0.0..1.0 | NONE | 0.6 | The launch starts when the motor runs and the throttle of the pilot is at this value or above, 0 to 1. Only a craft with the Guidance "pilot_only" uses it. |

## $.Use.Functions[][Type=launch].Seat: Attach

A place relative to a bone of the model.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone. |
| Offset | offset vector | PIXELS | [0.0,0.0,0.0] | Moves the thing from the bone. |
| Rotation | rotation vector | DEGREES | [0.0,0.0,0.0] | Turns the thing around the X, Y and Z axes. |
| Scale | number 0.01..100.0 | NONE | 1.0 | The scale. |

## $.Use.Functions[][Type=launch].SeatOverrides{}: Attach

A place relative to a bone of the model.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone. |
| Offset | offset vector | PIXELS | [0.0,0.0,0.0] | Moves the thing from the bone. |
| Rotation | rotation vector | DEGREES | [0.0,0.0,0.0] | Turns the thing around the X, Y and Z axes. |
| Scale | number 0.01..100.0 | NONE | 1.0 | The scale. |

## $.Use.Functions[][Type=charge]: charge

The object is a charge, for example a mine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Round | projectile id or a block with From | NONE | required | The round that explodes. Its item is the item of the object, if the object has none. |
| Fuze | block fuze of a charge | NONE | absent | The part that a player sets and takes out. If the key is absent, the charge always has its fuze. |
| ArmingDelay | number 0..600, rounded to a tick (1/20) | SECONDS | 3.0 | The time from the set fuze, or from the placement, to the armed charge. |
| When | condition | NONE | absent | The armed charge explodes when this condition is true. If the key is absent, only a signal, a blow or an explosion sets it off. |
| TriggerDelay | number 0..60, rounded to a tick (1/20) | SECONDS | 0.0 | The time from the moment that the condition, a signal or the self-destruction sets the charge off to the explosion. At its start the object sends the mark "trigger" to its cues, and the removal of the fuze stops it. A destroyed charge, or one that a different explosion sets off, does not wait. |
| Sense | block sense | NONE | absent | The charge feels what comes near. If the key is absent, it feels only what touches it. |
| SelfDestruct | block self-destruct | NONE | absent | The end of an armed charge after a time. If the key is absent, it stays. |
| Cord | block cord | NONE | absent | A player can join the charge to a second one. If the key is absent, he cannot. |

## $.Use.Functions[][Type=charge].Fuze: fuze of a charge

The part that a player sets and takes out.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the fuze. It is hidden while the fuze is out. |

## $.Use.Functions[][Type=charge].Sense: sense

The charge feels what comes near.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Reach | number 0.5..32.0 | BLOCKS | required | How far it feels a target. |
| Targets | list of target: craft, living | NONE | [] | What it feels: craft, living. If the key is absent, it feels both. |

## $.Use.Functions[][Type=charge].SelfDestruct: self-destruct

The end of an armed charge after a time.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| After | number 1..2592000, rounded to a tick (1/20) | SECONDS | required | The time from the armed charge to its end. The time in a chunk that is not loaded counts. |
| Share | number 0.0..1.0 | SHARE | 0.5 | The chance that the charge explodes at this time. Else it goes away. |

## $.Use.Functions[][Type=charge].Cord: cord

A player can join the charge to a second one. They explode together.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Reach | number 1.0..64.0 | BLOCKS | required | How long a cord can be. The shorter value of the two charges counts. |

## $.Use.Functions[][Type=mymod:name]: function of an add-on

What the mod of the id does with the object.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Type | id of an add-on | NONE | required | The id of the function, for example mymod:beacon. |
| Settings | object | NONE | absent | The settings of a behaviour of an add-on. The mod of the behaviour declares the keys. This key is permitted only beside the id of an add-on, for example mymod:nova. |

## $.Use.InteractZones[]: zone

A place on a craft or an object that a player can click.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the place. |
| Bone | string or a list of them | NONE | absent | The collision bone of the place. If the key is absent, it is the bone with the name of the id. A list makes one place for each bone, and the other keys are the same. The id of each place is the id, "_" and the bone: wheel_left1. |
| Home | boolean | NONE | false | If it is true, the place stays where its part belongs, also while the part is off, bent or torn. The part needs no model there. If it is false, the place moves with the part and goes away with it. |
| Trigger | trigger | NONE | "hover" | How the player uses the place. |
| Header | list of block Menu header | NONE | [] | The headers of the menu. The menu shows the first one whose When is true. |
| Rows | list of row object or preset id | NONE | [] | The rows of the menu, or the ids of presets. |
| When | condition | NONE | {} | The player can use the place only while this condition is true. |
| Outline | boolean or outline block | NONE | absent | The line around the place while the player looks at it. If the key is absent, there is no line. |
| View | block Part view | NONE | absent | How the item viewer turns the model to show this place. |
| Label | text string or language map | NONE | absent | The title of the place that the player sees. |
| Seats | list of seat id | NONE | [] | The ids of the seats from which a player can use this place. |
| Reach | hand motion | NONE | absent | How the hand of the player in the seat goes to this place. If the key is absent, it is the movement of the seat. |
| Readout | block Part readout | NONE | absent | A value that the card in the cab shows. |
| Shift | gear lever | NONE | absent | Makes this place the gear lever. |

## $.Use.InteractZones[].Header[]: Menu header

One header of a menu.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Label | string | NONE | required | The language key of the text. |
| Args | list of string | NONE | [] | The variables that go into the text. |
| When | condition | NONE | {} | The condition for this header. |

## $.Use.InteractZones[].Rows[]: Menu row

One row of a menu.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Label | string | NONE | required | The language key of the text. |
| Args | list of string | NONE | [] | The variables that go into the text. |
| When | condition | NONE | {} | The menu shows the row only while this condition is true. |
| Ready | condition | NONE | {} | The player can use the row only while this condition is true. If not, the row is grey. |
| Item | block item match | NONE | absent | The item that the player must have. Without it, the row is grey. |
| Each | boolean | NONE | false | Shows one row for each type of item that agrees with Item. |
| Does | list of effects | NONE | required | What the row does. |
| Hits | whole number or variable name | NONE | 0 | The number of left clicks with sneak that the row needs, or a variable with that number. 0 uses only the interact key. |
| Needs | string | NONE | absent | The language key of the text beside the row while the player does not have the item. |
| Step | boolean | NONE | false | The menu opens at this row while the player can do it. |
| Value | string | NONE | absent | A variable that the row shows on the right. |
| Segments | integer | NONE | 0 | Shows Value as a bar with this number of segments. 0 shows text. |
| States | string | NONE | absent | The id of a mechanism. The menu shows one row for each of its states. |
| Stations | string | NONE | absent | The id of a list. The menu shows one row for each entry of the list. |
| Hold | number 0.0..60.0 | SECONDS | 0.0 | The time that the player holds the interact key and looks at the place. Then the row runs. 0 runs it on one press. A row on an item in a slot does not wait. |
| Mark | string | NONE | absent | A name. When the row starts, the cues with "On": "mark" and this name play for the players who see the carrier. |
| Cues | block Row cues | NONE | 0 | What the row plays at each step: a cue id, a cue or a list. A cue with no Bone plays at the place of the zone. A row on an item in a slot plays nothing. |
| Hand | platform id | NONE | absent | The id of the hand platform that the player has in the hands while the player holds the row. All players see it. The row must have Hold. A row on an item in a slot does not use it. |

## $.Use.InteractZones[].Rows[].Item: item match

Which item is necessary. Write only one of the keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Item | string | NONE | absent | The id of the item. |
| Category | string | NONE | absent | The category of a pack item. |
| Device | device id | NONE | absent | The id of a device. |
| Tool | string | NONE | absent | The id of a tool. |

## $.Use.InteractZones[].Rows[].Cues: Row cues

What a menu row plays at each of its steps, for all players near it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Start | cue id or cue or a list of them | NONE | [] | Plays when the player starts the row. |
| Hold | cue id or cue or a list of them | NONE | [] | Plays again and again from the start to the end of the row. The row must have Hold. |
| Stop | cue id or cue or a list of them | NONE | [] | Plays when the player stops too early, or cannot do the row. The row must have Hold. |
| Done | cue id or cue or a list of them | NONE | [] | Plays when the row is done. |

## $.Use.InteractZones[].Rows[].Cues.Start: Row cue

What one step of a menu row plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone or a list of them | NONE | absent | The bones where the cue plays. If the key is absent, it plays at the usual point of the object. |
| Surface | boolean | NONE | false | The particles start at the surface of the water above or below the place. |
| Particles | list of block particle | NONE | absent | The particles of the cue. |
| Sound | sound profile block | NONE | absent | The sound of the cue. |
| Shake | shake preset id or block shake or a list of them | NONE | absent | The shakes of the camera. |
| Glare | block Glare | NONE | absent | Makes the thermal picture dark for one frame. |
| Light | block Light | NONE | absent | A lamp. Use it only in Hold. |
| Emissive | block Emissive | NONE | absent | A glow of the bones. Use it only in Hold. |
| Gain | block Gain | NONE | absent | A variable that changes the strength of the lamp, the glow, the sound or the shot. |
| Heat | block Heat | NONE | absent | Colours the glow by its temperature. It needs a Light or an Emissive. |
| Trail | block Trail | NONE | absent | A line that each bone leaves in the air. Use it only in Hold. |
| Clip | clip reference or block Clip | NONE | absent | The animation that the model plays. |
| Jolt | list of block Jolt | NONE | [] | Kicks to parts that swing. Do not use it in Hold. |
| Impulse | block Impulse | NONE | absent | A short push that moves bones. Do not use it in Hold. |
| Throw | block Throw | NONE | absent | A part that flies away. Do not use it in Hold. |
| Delay | number | SECONDS | absent | The delay, up to 5. In Hold the full cue waits. In Start, Stop and Done only the particles and Throw wait. |
| From | non-empty string | NONE | absent | The library cue to start from, a file in data/<pack>/cues/. |

## $.Use.InteractZones[].Rows[].Cues.Start.Particles[]: particle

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

## $.Use.InteractZones[].Rows[].Cues.Start.Sound: sound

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

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Layers[]: sound layer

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

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot: pilot sound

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

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Layers[]: sound layer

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

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Use.InteractZones[].Rows[].Cues.Start.Sound.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Use.InteractZones[].Rows[].Cues.Start.Shake[]: shake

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

## $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Blur: shake blur

The blur of the screen during a shake.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Strength | number | PIXELS | absent | The strength of the blur. |
| Sharp | number | NONE | absent | The part of the screen that stays sharp. |
| Full | number | NONE | absent | The part of the screen where the blur is full. It must be larger than Sharp. |

## $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Movement: shake movement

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

## $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Falloff: shake falloff

How a shake becomes weak with the distance and with the sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Exponent | number | NONE | absent | How the shake becomes weak up to Radius. 1 is even. A higher value makes it weak sooner. |
| Inside | number | NONE | absent | Multiplies the shake for the player who controls the craft or sits in it. |
| Loudness | number | DECIBELS | absent | The level of the sound at which the shake has the strength of Scale. 0 ignores the sound. |
| Radius | number | BLOCKS | absent | The distance at which the shake ends. 0 shakes only the player who controls the craft. |
| Reach | number | NONE | absent | The part of the sound distance that replaces Radius, from 0 to 1. 0 uses Radius. |

## $.Use.InteractZones[].Rows[].Cues.Start.Glare: Glare

Makes the thermal picture dark for one frame.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Dim | number | NONE | required | How dark the picture is, above 0 and up to 1. 1 is black. |

## $.Use.InteractZones[].Rows[].Cues.Start.Light: Light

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

## $.Use.InteractZones[].Rows[].Cues.Start.Light.Cone: Cone

The cone of a spot light.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number above 0 up to 180 | DEGREES | required | The full angle of the cone. |
| Soft | number 0.0..1.0 | NONE | 0.25 | The part of the cone that becomes dark to its edge. |

## $.Use.InteractZones[].Rows[].Cues.Start.Light.Shape: Shape

The form of a light. Write only one of the keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Line | block Line | NONE | absent | The light is a line. |
| Rect | block Rect | NONE | absent | The light is a rectangle. |
| Solid | block Solid | NONE | absent | The light is a box. |

## $.Use.InteractZones[].Rows[].Cues.Start.Light.Shape.Line: Line

A line that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Length | number | PIXELS | required | The length of the line. |
| Width | number | PIXELS | required | The width of the line. |

## $.Use.InteractZones[].Rows[].Cues.Start.Light.Shape.Rect: Rect

A rectangle that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the rectangle. |
| Height | number | PIXELS | required | The height of the rectangle. |

## $.Use.InteractZones[].Rows[].Cues.Start.Light.Shape.Solid: Solid

A box that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the box. |
| Height | number | PIXELS | required | The height of the box. |
| Depth | number | PIXELS | required | The depth of the box. |

## $.Use.InteractZones[].Rows[].Cues.Start.Light.Profile: Profile

How the brightness changes with the distance and with the angle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Distance | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the lamp to Radius. |
| Angle | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the centre of the cone to its edge. |

## $.Use.InteractZones[].Rows[].Cues.Start.Light.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Use.InteractZones[].Rows[].Cues.Start.Light.Laser: Laser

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

## $.Use.InteractZones[].Rows[].Cues.Start.Light.Laser.Line: Line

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

## $.Use.InteractZones[].Rows[].Cues.Start.Light.Laser.Dot: Dot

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

## $.Use.InteractZones[].Rows[].Cues.Start.Emissive: Emissive

How the bones of the cue glow.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| On | number 0.0..1.0 | NONE | 1.0 | The brightness of the glow while the cue holds. |
| Off | number 0.0..1.0 | NONE | 0.0 | The brightness of the glow while the cue does not hold. |
| Texture | non-empty string | NONE | absent | The texture of the glow. If the key is absent, it is the texture of the model with _e at the end of its name. |
| Spread | block Spread | NONE | absent | How the glow becomes weak along the bones. If the key is absent, all of it has the same brightness. |
| Band | block Band | NONE | absent | How much of the glow the eye and night vision see. |

## $.Use.InteractZones[].Rows[].Cues.Start.Emissive.Spread: Spread

How the glow becomes weak along the bones.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Origin | model bone | NONE | absent | The bone where the glow is brightest. If the key is absent, it is the centre of the bones. |
| Falloff | number 0.0..1.0 | NONE | 0.38 | The part of the glow that is lost at the distance Reach. |
| Reach | number above 0 | PIXELS | absent | The distance for Falloff. If the key is absent, it is the farthest point of the bones. |

## $.Use.InteractZones[].Rows[].Cues.Start.Emissive.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Use.InteractZones[].Rows[].Cues.Start.Gain: Gain

A variable that changes the strength of a lamp, a glow or a sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Lag | number | SECONDS | 0.0 | The time in which the strength follows the variable. 0 follows it immediately. |
| Start | number | NONE | 0.0 | The value of the variable at which the strength is 0. |
| End | number | NONE | 1.0 | The value of the variable at which the strength is 1. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Use.InteractZones[].Rows[].Cues.Start.Heat: Heat

Colours the glow by its temperature.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Temperature | number | CELSIUS | 500.0 | The temperature at full strength. |

## $.Use.InteractZones[].Rows[].Cues.Start.Trail: Trail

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

## $.Use.InteractZones[].Rows[].Cues.Start.Clip: Clip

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

## $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[]: Hold

What the limbs hold from one moment of the clip.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| At | number | SECONDS | required | The moment in the clip. |
| Duration | number | SECONDS | absent | The time to go to the hold. If the key is absent, it is the time of the parts menu or of the seat. |
| left_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| left_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |

## $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].left_arm: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].right_arm: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].left_leg: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].right_leg: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Start.Jolt[]: Jolt

A kick to a part that swings.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone to kick. It must have the motion "swing" and an Axis. |
| RotationRate | number | DEGREES_PER_SECOND | required | The speed of the kick. A positive value opens the hinge. |

## $.Use.InteractZones[].Rows[].Cues.Start.Impulse: Impulse

A short push that moves bones. A bone reads it in Drive as impulse:<Name>.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Name | non-empty string | NONE | required | The name of the impulse. It has the form of a variable name. |
| Value | number | NONE | 1.0 | The value at the start. It goes down to 0. |
| Duration | number | SECONDS | 0.3 | The time in which the value goes down to 0. |

## $.Use.InteractZones[].Rows[].Cues.Start.Throw: Throw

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

## $.Use.InteractZones[].Rows[].Cues.Hold: Row cue

What one step of a menu row plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone or a list of them | NONE | absent | The bones where the cue plays. If the key is absent, it plays at the usual point of the object. |
| Surface | boolean | NONE | false | The particles start at the surface of the water above or below the place. |
| Particles | list of block particle | NONE | absent | The particles of the cue. |
| Sound | sound profile block | NONE | absent | The sound of the cue. |
| Shake | shake preset id or block shake or a list of them | NONE | absent | The shakes of the camera. |
| Glare | block Glare | NONE | absent | Makes the thermal picture dark for one frame. |
| Light | block Light | NONE | absent | A lamp. Use it only in Hold. |
| Emissive | block Emissive | NONE | absent | A glow of the bones. Use it only in Hold. |
| Gain | block Gain | NONE | absent | A variable that changes the strength of the lamp, the glow, the sound or the shot. |
| Heat | block Heat | NONE | absent | Colours the glow by its temperature. It needs a Light or an Emissive. |
| Trail | block Trail | NONE | absent | A line that each bone leaves in the air. Use it only in Hold. |
| Clip | clip reference or block Clip | NONE | absent | The animation that the model plays. |
| Jolt | list of block Jolt | NONE | [] | Kicks to parts that swing. Do not use it in Hold. |
| Impulse | block Impulse | NONE | absent | A short push that moves bones. Do not use it in Hold. |
| Throw | block Throw | NONE | absent | A part that flies away. Do not use it in Hold. |
| Delay | number | SECONDS | absent | The delay, up to 5. In Hold the full cue waits. In Start, Stop and Done only the particles and Throw wait. |
| From | non-empty string | NONE | absent | The library cue to start from, a file in data/<pack>/cues/. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Particles[]: particle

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound: sound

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Layers[]: sound layer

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot: pilot sound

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Layers[]: sound layer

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Shake[]: shake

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Blur: shake blur

The blur of the screen during a shake.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Strength | number | PIXELS | absent | The strength of the blur. |
| Sharp | number | NONE | absent | The part of the screen that stays sharp. |
| Full | number | NONE | absent | The part of the screen where the blur is full. It must be larger than Sharp. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Movement: shake movement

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Falloff: shake falloff

How a shake becomes weak with the distance and with the sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Exponent | number | NONE | absent | How the shake becomes weak up to Radius. 1 is even. A higher value makes it weak sooner. |
| Inside | number | NONE | absent | Multiplies the shake for the player who controls the craft or sits in it. |
| Loudness | number | DECIBELS | absent | The level of the sound at which the shake has the strength of Scale. 0 ignores the sound. |
| Radius | number | BLOCKS | absent | The distance at which the shake ends. 0 shakes only the player who controls the craft. |
| Reach | number | NONE | absent | The part of the sound distance that replaces Radius, from 0 to 1. 0 uses Radius. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Glare: Glare

Makes the thermal picture dark for one frame.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Dim | number | NONE | required | How dark the picture is, above 0 and up to 1. 1 is black. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Light: Light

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Light.Cone: Cone

The cone of a spot light.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number above 0 up to 180 | DEGREES | required | The full angle of the cone. |
| Soft | number 0.0..1.0 | NONE | 0.25 | The part of the cone that becomes dark to its edge. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Light.Shape: Shape

The form of a light. Write only one of the keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Line | block Line | NONE | absent | The light is a line. |
| Rect | block Rect | NONE | absent | The light is a rectangle. |
| Solid | block Solid | NONE | absent | The light is a box. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Light.Shape.Line: Line

A line that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Length | number | PIXELS | required | The length of the line. |
| Width | number | PIXELS | required | The width of the line. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Light.Shape.Rect: Rect

A rectangle that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the rectangle. |
| Height | number | PIXELS | required | The height of the rectangle. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Light.Shape.Solid: Solid

A box that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the box. |
| Height | number | PIXELS | required | The height of the box. |
| Depth | number | PIXELS | required | The depth of the box. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Light.Profile: Profile

How the brightness changes with the distance and with the angle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Distance | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the lamp to Radius. |
| Angle | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the centre of the cone to its edge. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Light.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Light.Laser: Laser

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Light.Laser.Line: Line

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Light.Laser.Dot: Dot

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Emissive: Emissive

How the bones of the cue glow.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| On | number 0.0..1.0 | NONE | 1.0 | The brightness of the glow while the cue holds. |
| Off | number 0.0..1.0 | NONE | 0.0 | The brightness of the glow while the cue does not hold. |
| Texture | non-empty string | NONE | absent | The texture of the glow. If the key is absent, it is the texture of the model with _e at the end of its name. |
| Spread | block Spread | NONE | absent | How the glow becomes weak along the bones. If the key is absent, all of it has the same brightness. |
| Band | block Band | NONE | absent | How much of the glow the eye and night vision see. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Emissive.Spread: Spread

How the glow becomes weak along the bones.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Origin | model bone | NONE | absent | The bone where the glow is brightest. If the key is absent, it is the centre of the bones. |
| Falloff | number 0.0..1.0 | NONE | 0.38 | The part of the glow that is lost at the distance Reach. |
| Reach | number above 0 | PIXELS | absent | The distance for Falloff. If the key is absent, it is the farthest point of the bones. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Emissive.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Gain: Gain

A variable that changes the strength of a lamp, a glow or a sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Lag | number | SECONDS | 0.0 | The time in which the strength follows the variable. 0 follows it immediately. |
| Start | number | NONE | 0.0 | The value of the variable at which the strength is 0. |
| End | number | NONE | 1.0 | The value of the variable at which the strength is 1. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Heat: Heat

Colours the glow by its temperature.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Temperature | number | CELSIUS | 500.0 | The temperature at full strength. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Trail: Trail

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Clip: Clip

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[]: Hold

What the limbs hold from one moment of the clip.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| At | number | SECONDS | required | The moment in the clip. |
| Duration | number | SECONDS | absent | The time to go to the hold. If the key is absent, it is the time of the parts menu or of the seat. |
| left_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| left_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].left_arm: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].right_arm: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].left_leg: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].right_leg: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Hold.Jolt[]: Jolt

A kick to a part that swings.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone to kick. It must have the motion "swing" and an Axis. |
| RotationRate | number | DEGREES_PER_SECOND | required | The speed of the kick. A positive value opens the hinge. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Impulse: Impulse

A short push that moves bones. A bone reads it in Drive as impulse:<Name>.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Name | non-empty string | NONE | required | The name of the impulse. It has the form of a variable name. |
| Value | number | NONE | 1.0 | The value at the start. It goes down to 0. |
| Duration | number | SECONDS | 0.3 | The time in which the value goes down to 0. |

## $.Use.InteractZones[].Rows[].Cues.Hold.Throw: Throw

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

## $.Use.InteractZones[].Rows[].Cues.Stop: Row cue

What one step of a menu row plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone or a list of them | NONE | absent | The bones where the cue plays. If the key is absent, it plays at the usual point of the object. |
| Surface | boolean | NONE | false | The particles start at the surface of the water above or below the place. |
| Particles | list of block particle | NONE | absent | The particles of the cue. |
| Sound | sound profile block | NONE | absent | The sound of the cue. |
| Shake | shake preset id or block shake or a list of them | NONE | absent | The shakes of the camera. |
| Glare | block Glare | NONE | absent | Makes the thermal picture dark for one frame. |
| Light | block Light | NONE | absent | A lamp. Use it only in Hold. |
| Emissive | block Emissive | NONE | absent | A glow of the bones. Use it only in Hold. |
| Gain | block Gain | NONE | absent | A variable that changes the strength of the lamp, the glow, the sound or the shot. |
| Heat | block Heat | NONE | absent | Colours the glow by its temperature. It needs a Light or an Emissive. |
| Trail | block Trail | NONE | absent | A line that each bone leaves in the air. Use it only in Hold. |
| Clip | clip reference or block Clip | NONE | absent | The animation that the model plays. |
| Jolt | list of block Jolt | NONE | [] | Kicks to parts that swing. Do not use it in Hold. |
| Impulse | block Impulse | NONE | absent | A short push that moves bones. Do not use it in Hold. |
| Throw | block Throw | NONE | absent | A part that flies away. Do not use it in Hold. |
| Delay | number | SECONDS | absent | The delay, up to 5. In Hold the full cue waits. In Start, Stop and Done only the particles and Throw wait. |
| From | non-empty string | NONE | absent | The library cue to start from, a file in data/<pack>/cues/. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Particles[]: particle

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound: sound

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Layers[]: sound layer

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot: pilot sound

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Layers[]: sound layer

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Shake[]: shake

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Blur: shake blur

The blur of the screen during a shake.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Strength | number | PIXELS | absent | The strength of the blur. |
| Sharp | number | NONE | absent | The part of the screen that stays sharp. |
| Full | number | NONE | absent | The part of the screen where the blur is full. It must be larger than Sharp. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Movement: shake movement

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Falloff: shake falloff

How a shake becomes weak with the distance and with the sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Exponent | number | NONE | absent | How the shake becomes weak up to Radius. 1 is even. A higher value makes it weak sooner. |
| Inside | number | NONE | absent | Multiplies the shake for the player who controls the craft or sits in it. |
| Loudness | number | DECIBELS | absent | The level of the sound at which the shake has the strength of Scale. 0 ignores the sound. |
| Radius | number | BLOCKS | absent | The distance at which the shake ends. 0 shakes only the player who controls the craft. |
| Reach | number | NONE | absent | The part of the sound distance that replaces Radius, from 0 to 1. 0 uses Radius. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Glare: Glare

Makes the thermal picture dark for one frame.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Dim | number | NONE | required | How dark the picture is, above 0 and up to 1. 1 is black. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Light: Light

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Light.Cone: Cone

The cone of a spot light.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number above 0 up to 180 | DEGREES | required | The full angle of the cone. |
| Soft | number 0.0..1.0 | NONE | 0.25 | The part of the cone that becomes dark to its edge. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Light.Shape: Shape

The form of a light. Write only one of the keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Line | block Line | NONE | absent | The light is a line. |
| Rect | block Rect | NONE | absent | The light is a rectangle. |
| Solid | block Solid | NONE | absent | The light is a box. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Light.Shape.Line: Line

A line that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Length | number | PIXELS | required | The length of the line. |
| Width | number | PIXELS | required | The width of the line. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Light.Shape.Rect: Rect

A rectangle that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the rectangle. |
| Height | number | PIXELS | required | The height of the rectangle. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Light.Shape.Solid: Solid

A box that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the box. |
| Height | number | PIXELS | required | The height of the box. |
| Depth | number | PIXELS | required | The depth of the box. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Light.Profile: Profile

How the brightness changes with the distance and with the angle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Distance | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the lamp to Radius. |
| Angle | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the centre of the cone to its edge. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Light.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Light.Laser: Laser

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Light.Laser.Line: Line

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Light.Laser.Dot: Dot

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Emissive: Emissive

How the bones of the cue glow.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| On | number 0.0..1.0 | NONE | 1.0 | The brightness of the glow while the cue holds. |
| Off | number 0.0..1.0 | NONE | 0.0 | The brightness of the glow while the cue does not hold. |
| Texture | non-empty string | NONE | absent | The texture of the glow. If the key is absent, it is the texture of the model with _e at the end of its name. |
| Spread | block Spread | NONE | absent | How the glow becomes weak along the bones. If the key is absent, all of it has the same brightness. |
| Band | block Band | NONE | absent | How much of the glow the eye and night vision see. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Emissive.Spread: Spread

How the glow becomes weak along the bones.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Origin | model bone | NONE | absent | The bone where the glow is brightest. If the key is absent, it is the centre of the bones. |
| Falloff | number 0.0..1.0 | NONE | 0.38 | The part of the glow that is lost at the distance Reach. |
| Reach | number above 0 | PIXELS | absent | The distance for Falloff. If the key is absent, it is the farthest point of the bones. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Emissive.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Gain: Gain

A variable that changes the strength of a lamp, a glow or a sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Lag | number | SECONDS | 0.0 | The time in which the strength follows the variable. 0 follows it immediately. |
| Start | number | NONE | 0.0 | The value of the variable at which the strength is 0. |
| End | number | NONE | 1.0 | The value of the variable at which the strength is 1. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Heat: Heat

Colours the glow by its temperature.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Temperature | number | CELSIUS | 500.0 | The temperature at full strength. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Trail: Trail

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Clip: Clip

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[]: Hold

What the limbs hold from one moment of the clip.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| At | number | SECONDS | required | The moment in the clip. |
| Duration | number | SECONDS | absent | The time to go to the hold. If the key is absent, it is the time of the parts menu or of the seat. |
| left_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| left_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].left_arm: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].right_arm: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].left_leg: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].right_leg: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Stop.Jolt[]: Jolt

A kick to a part that swings.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone to kick. It must have the motion "swing" and an Axis. |
| RotationRate | number | DEGREES_PER_SECOND | required | The speed of the kick. A positive value opens the hinge. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Impulse: Impulse

A short push that moves bones. A bone reads it in Drive as impulse:<Name>.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Name | non-empty string | NONE | required | The name of the impulse. It has the form of a variable name. |
| Value | number | NONE | 1.0 | The value at the start. It goes down to 0. |
| Duration | number | SECONDS | 0.3 | The time in which the value goes down to 0. |

## $.Use.InteractZones[].Rows[].Cues.Stop.Throw: Throw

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

## $.Use.InteractZones[].Rows[].Cues.Done: Row cue

What one step of a menu row plays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone or a list of them | NONE | absent | The bones where the cue plays. If the key is absent, it plays at the usual point of the object. |
| Surface | boolean | NONE | false | The particles start at the surface of the water above or below the place. |
| Particles | list of block particle | NONE | absent | The particles of the cue. |
| Sound | sound profile block | NONE | absent | The sound of the cue. |
| Shake | shake preset id or block shake or a list of them | NONE | absent | The shakes of the camera. |
| Glare | block Glare | NONE | absent | Makes the thermal picture dark for one frame. |
| Light | block Light | NONE | absent | A lamp. Use it only in Hold. |
| Emissive | block Emissive | NONE | absent | A glow of the bones. Use it only in Hold. |
| Gain | block Gain | NONE | absent | A variable that changes the strength of the lamp, the glow, the sound or the shot. |
| Heat | block Heat | NONE | absent | Colours the glow by its temperature. It needs a Light or an Emissive. |
| Trail | block Trail | NONE | absent | A line that each bone leaves in the air. Use it only in Hold. |
| Clip | clip reference or block Clip | NONE | absent | The animation that the model plays. |
| Jolt | list of block Jolt | NONE | [] | Kicks to parts that swing. Do not use it in Hold. |
| Impulse | block Impulse | NONE | absent | A short push that moves bones. Do not use it in Hold. |
| Throw | block Throw | NONE | absent | A part that flies away. Do not use it in Hold. |
| Delay | number | SECONDS | absent | The delay, up to 5. In Hold the full cue waits. In Start, Stop and Done only the particles and Throw wait. |
| From | non-empty string | NONE | absent | The library cue to start from, a file in data/<pack>/cues/. |

## $.Use.InteractZones[].Rows[].Cues.Done.Particles[]: particle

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

## $.Use.InteractZones[].Rows[].Cues.Done.Sound: sound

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

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Layers[]: sound layer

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

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot: pilot sound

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

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Layers[]: sound layer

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

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Use.InteractZones[].Rows[].Cues.Done.Sound.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Use.InteractZones[].Rows[].Cues.Done.Shake[]: shake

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

## $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Blur: shake blur

The blur of the screen during a shake.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Strength | number | PIXELS | absent | The strength of the blur. |
| Sharp | number | NONE | absent | The part of the screen that stays sharp. |
| Full | number | NONE | absent | The part of the screen where the blur is full. It must be larger than Sharp. |

## $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Movement: shake movement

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

## $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Falloff: shake falloff

How a shake becomes weak with the distance and with the sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Exponent | number | NONE | absent | How the shake becomes weak up to Radius. 1 is even. A higher value makes it weak sooner. |
| Inside | number | NONE | absent | Multiplies the shake for the player who controls the craft or sits in it. |
| Loudness | number | DECIBELS | absent | The level of the sound at which the shake has the strength of Scale. 0 ignores the sound. |
| Radius | number | BLOCKS | absent | The distance at which the shake ends. 0 shakes only the player who controls the craft. |
| Reach | number | NONE | absent | The part of the sound distance that replaces Radius, from 0 to 1. 0 uses Radius. |

## $.Use.InteractZones[].Rows[].Cues.Done.Glare: Glare

Makes the thermal picture dark for one frame.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Dim | number | NONE | required | How dark the picture is, above 0 and up to 1. 1 is black. |

## $.Use.InteractZones[].Rows[].Cues.Done.Light: Light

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

## $.Use.InteractZones[].Rows[].Cues.Done.Light.Cone: Cone

The cone of a spot light.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number above 0 up to 180 | DEGREES | required | The full angle of the cone. |
| Soft | number 0.0..1.0 | NONE | 0.25 | The part of the cone that becomes dark to its edge. |

## $.Use.InteractZones[].Rows[].Cues.Done.Light.Shape: Shape

The form of a light. Write only one of the keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Line | block Line | NONE | absent | The light is a line. |
| Rect | block Rect | NONE | absent | The light is a rectangle. |
| Solid | block Solid | NONE | absent | The light is a box. |

## $.Use.InteractZones[].Rows[].Cues.Done.Light.Shape.Line: Line

A line that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Length | number | PIXELS | required | The length of the line. |
| Width | number | PIXELS | required | The width of the line. |

## $.Use.InteractZones[].Rows[].Cues.Done.Light.Shape.Rect: Rect

A rectangle that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the rectangle. |
| Height | number | PIXELS | required | The height of the rectangle. |

## $.Use.InteractZones[].Rows[].Cues.Done.Light.Shape.Solid: Solid

A box that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the box. |
| Height | number | PIXELS | required | The height of the box. |
| Depth | number | PIXELS | required | The depth of the box. |

## $.Use.InteractZones[].Rows[].Cues.Done.Light.Profile: Profile

How the brightness changes with the distance and with the angle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Distance | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the lamp to Radius. |
| Angle | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the centre of the cone to its edge. |

## $.Use.InteractZones[].Rows[].Cues.Done.Light.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Use.InteractZones[].Rows[].Cues.Done.Light.Laser: Laser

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

## $.Use.InteractZones[].Rows[].Cues.Done.Light.Laser.Line: Line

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

## $.Use.InteractZones[].Rows[].Cues.Done.Light.Laser.Dot: Dot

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

## $.Use.InteractZones[].Rows[].Cues.Done.Emissive: Emissive

How the bones of the cue glow.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| On | number 0.0..1.0 | NONE | 1.0 | The brightness of the glow while the cue holds. |
| Off | number 0.0..1.0 | NONE | 0.0 | The brightness of the glow while the cue does not hold. |
| Texture | non-empty string | NONE | absent | The texture of the glow. If the key is absent, it is the texture of the model with _e at the end of its name. |
| Spread | block Spread | NONE | absent | How the glow becomes weak along the bones. If the key is absent, all of it has the same brightness. |
| Band | block Band | NONE | absent | How much of the glow the eye and night vision see. |

## $.Use.InteractZones[].Rows[].Cues.Done.Emissive.Spread: Spread

How the glow becomes weak along the bones.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Origin | model bone | NONE | absent | The bone where the glow is brightest. If the key is absent, it is the centre of the bones. |
| Falloff | number 0.0..1.0 | NONE | 0.38 | The part of the glow that is lost at the distance Reach. |
| Reach | number above 0 | PIXELS | absent | The distance for Falloff. If the key is absent, it is the farthest point of the bones. |

## $.Use.InteractZones[].Rows[].Cues.Done.Emissive.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Use.InteractZones[].Rows[].Cues.Done.Gain: Gain

A variable that changes the strength of a lamp, a glow or a sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Lag | number | SECONDS | 0.0 | The time in which the strength follows the variable. 0 follows it immediately. |
| Start | number | NONE | 0.0 | The value of the variable at which the strength is 0. |
| End | number | NONE | 1.0 | The value of the variable at which the strength is 1. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Use.InteractZones[].Rows[].Cues.Done.Heat: Heat

Colours the glow by its temperature.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Temperature | number | CELSIUS | 500.0 | The temperature at full strength. |

## $.Use.InteractZones[].Rows[].Cues.Done.Trail: Trail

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

## $.Use.InteractZones[].Rows[].Cues.Done.Clip: Clip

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

## $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[]: Hold

What the limbs hold from one moment of the clip.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| At | number | SECONDS | required | The moment in the clip. |
| Duration | number | SECONDS | absent | The time to go to the hold. If the key is absent, it is the time of the parts menu or of the seat. |
| left_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| left_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |

## $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].left_arm: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].right_arm: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].left_leg: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].right_leg: limb hold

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

## $.Use.InteractZones[].Rows[].Cues.Done.Jolt[]: Jolt

A kick to a part that swings.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone to kick. It must have the motion "swing" and an Axis. |
| RotationRate | number | DEGREES_PER_SECOND | required | The speed of the kick. A positive value opens the hinge. |

## $.Use.InteractZones[].Rows[].Cues.Done.Impulse: Impulse

A short push that moves bones. A bone reads it in Drive as impulse:<Name>.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Name | non-empty string | NONE | required | The name of the impulse. It has the form of a variable name. |
| Value | number | NONE | 1.0 | The value at the start. It goes down to 0. |
| Duration | number | SECONDS | 0.3 | The time in which the value goes down to 0. |

## $.Use.InteractZones[].Rows[].Cues.Done.Throw: Throw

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

## $.Use.InteractZones[].Rows[]: Preset row

The row of a preset with other keys. The keys of a menu row are optional here.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | string | NONE | absent | The id of a preset that has one row. Each key that you write replaces the key of that row, and null removes it. In Cues, this is true for each step. To take all rows of a preset, write only its id in Rows. |

## $.Use.InteractZones[].Outline: Part outline

The line around the place while the player looks at it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number 1.4E-45..0.1 | NONE | 0.006 | The width of the line, as a part of the height of the screen. |

## $.Use.InteractZones[].View: Part view

How the item viewer turns the model to show this place.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Yaw | number | DEGREES | required | The angle around the vertical axis. |

## $.Use.InteractZones[].Reach: reach

How a hand moves to a control, uses it and comes back.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | string | NONE | absent | The preset to start from, a file in presets/reaches. The other keys here replace its keys. |
| OutDuration | number | SECONDS | 0.4 | The time to go to the control. It must not be less than 0. |
| HoldDuration | number | SECONDS | 0.5 | The time on the control. It must not be less than 0. |
| Back | number | SECONDS | 0.45 | The time to come back from the control. It must not be less than 0. The three times together must be more than 0. |
| TwistDuration | number | SECONDS | 0.12 | The time to turn the hand on the control, and also the time to turn it back. It must not be less than 0. |
| ArcShare | number | NONE | 0.3 | How much the path of the hand bends toward the shoulder, as a part of its length. It must not be less than 0. |
| Arc | number | PIXELS | 4.0 | The largest bend of the path. It must not be less than 0. |
| Depth | number | PIXELS | 0.5 | How far the hand goes into the control. |
| Slide | number | PIXELS | 5.0 | How far the shoulder can move. It must not be less than 0. |
| TwistAngle | number | DEGREES | 0.0 | How far the hand turns on the control, for example with a key. |
| Push | number | PIXELS | 0.0 | How far the hand pushes a button in. It must not be less than 0. |

## $.Use.InteractZones[].Readout: Part readout

A value that the card in the cab shows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Var | string | NONE | required | The variable to show. |
| Lang | string | NONE | absent | The start of a language key. The game adds the value to it. If the key is absent, the card shows the value itself. |
| Percent | boolean | NONE | false | Shows a value from 0 to 1 as a percentage. |

## $.Use.InteractZones[].Shift: gear lever

The gear lever of a zone. The lever leans to the position of the gear.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Lever | string | NONE | required | The bone of the lever. It must have a Bones row with the motion "keyed". The Bone of the zone is the knob on the lever. |
| Side | number -90.0..90.0 | DEGREES | 0.0 | How far the lever turns around its Z axis for a gate position one step to the side. |
| Fore | number -90.0..90.0 | DEGREES | 0.0 | How far the lever turns around its X axis for a gate position one step forward. |

## $.Use.Repair: repair

What the wrench needs for a repair. One use of the wrench makes as many repairs as the hull needs and the player can pay.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Item | string | NONE | "minecraft:iron_ingot" | The item that a repair uses. |
| Amount | integer 1..64 | NONE | 1 | The number of items that one repair uses. |
| HealthPerItem | integer 1..100000 | NONE | 20 | The health that each item gives back. |

## $.Use.Rules: use list

A list of rows that say what a right click does.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Use | list of row object or preset id | NONE | required | The rows and the ids of presets, in order. The game uses the first row that agrees with the click. |

## $.Use.Rules.Use[]: use rule

What a click does. The game uses the first row whose Sneak, Empty, Item and When all agree.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sneak | boolean | NONE | absent | If it is true, the player must sneak. If it is false, the player must not sneak. If the key is absent, both are correct. |
| Empty | boolean | NONE | false | The hand must be empty. Do not use it with Item. |
| Item | block item match | NONE | absent | The item that must be in the hand. |
| When | condition object | NONE | {} | The condition for the row. If the key is absent, it is always true. |
| Does | list of effects | NONE | required | What the row does, in order. |

## $.Use.Rules.Use[].Item: item match

Which item is necessary. Write only one of the keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Item | string | NONE | absent | The id of the item. |
| Category | string | NONE | absent | The category of a pack item. |
| Device | device id | NONE | absent | The id of a device. |
| Tool | string | NONE | absent | The id of a tool. |

## $.Effects: object effects

The sounds, the particles and the variables.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Cues | list of cue rows | NONE | [] | The sounds, the particles, the clips and the lamps of the object. |
| Variables | map of variable blocks | NONE | {} | The variables of the object. Conditions and cues read them. |

## $.Effects.Cues: Cues

The cues of one object.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Cues | list of block Cue | NONE | required | The cues, in order. |

## $.Effects.Cues.Cues[]: Cue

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

## $.Effects.Cues.Cues[].Particles[]: particle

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

## $.Effects.Cues.Cues[].Sound: sound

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

## $.Effects.Cues.Cues[].Sound.Layers[]: sound layer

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

## $.Effects.Cues.Cues[].Sound.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Effects.Cues.Cues[].Sound.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Effects.Cues.Cues[].Sound.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Effects.Cues.Cues[].Sound.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Effects.Cues.Cues[].Sound.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Effects.Cues.Cues[].Sound.Pilot: pilot sound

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

## $.Effects.Cues.Cues[].Sound.Pilot.Layers[]: sound layer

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

## $.Effects.Cues.Cues[].Sound.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Effects.Cues.Cues[].Sound.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Effects.Cues.Cues[].Sound.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Effects.Cues.Cues[].Sound.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Effects.Cues.Cues[].Sound.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Effects.Cues.Cues[].Sound.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Effects.Cues.Cues[].Sound.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Effects.Cues.Cues[].Shake[]: shake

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

## $.Effects.Cues.Cues[].Shake[].Blur: shake blur

The blur of the screen during a shake.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Strength | number | PIXELS | absent | The strength of the blur. |
| Sharp | number | NONE | absent | The part of the screen that stays sharp. |
| Full | number | NONE | absent | The part of the screen where the blur is full. It must be larger than Sharp. |

## $.Effects.Cues.Cues[].Shake[].Movement: shake movement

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

## $.Effects.Cues.Cues[].Shake[].Falloff: shake falloff

How a shake becomes weak with the distance and with the sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Exponent | number | NONE | absent | How the shake becomes weak up to Radius. 1 is even. A higher value makes it weak sooner. |
| Inside | number | NONE | absent | Multiplies the shake for the player who controls the craft or sits in it. |
| Loudness | number | DECIBELS | absent | The level of the sound at which the shake has the strength of Scale. 0 ignores the sound. |
| Radius | number | BLOCKS | absent | The distance at which the shake ends. 0 shakes only the player who controls the craft. |
| Reach | number | NONE | absent | The part of the sound distance that replaces Radius, from 0 to 1. 0 uses Radius. |

## $.Effects.Cues.Cues[].Glare: Glare

Makes the thermal picture dark for one frame.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Dim | number | NONE | required | How dark the picture is, above 0 and up to 1. 1 is black. |

## $.Effects.Cues.Cues[].Light: Light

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

## $.Effects.Cues.Cues[].Light.Cone: Cone

The cone of a spot light.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number above 0 up to 180 | DEGREES | required | The full angle of the cone. |
| Soft | number 0.0..1.0 | NONE | 0.25 | The part of the cone that becomes dark to its edge. |

## $.Effects.Cues.Cues[].Light.Shape: Shape

The form of a light. Write only one of the keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Line | block Line | NONE | absent | The light is a line. |
| Rect | block Rect | NONE | absent | The light is a rectangle. |
| Solid | block Solid | NONE | absent | The light is a box. |

## $.Effects.Cues.Cues[].Light.Shape.Line: Line

A line that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Length | number | PIXELS | required | The length of the line. |
| Width | number | PIXELS | required | The width of the line. |

## $.Effects.Cues.Cues[].Light.Shape.Rect: Rect

A rectangle that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the rectangle. |
| Height | number | PIXELS | required | The height of the rectangle. |

## $.Effects.Cues.Cues[].Light.Shape.Solid: Solid

A box that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the box. |
| Height | number | PIXELS | required | The height of the box. |
| Depth | number | PIXELS | required | The depth of the box. |

## $.Effects.Cues.Cues[].Light.Profile: Profile

How the brightness changes with the distance and with the angle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Distance | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the lamp to Radius. |
| Angle | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the centre of the cone to its edge. |

## $.Effects.Cues.Cues[].Light.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Effects.Cues.Cues[].Light.Laser: Laser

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

## $.Effects.Cues.Cues[].Light.Laser.Line: Line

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

## $.Effects.Cues.Cues[].Light.Laser.Dot: Dot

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

## $.Effects.Cues.Cues[].Emissive: Emissive

How the bones of the cue glow.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| On | number 0.0..1.0 | NONE | 1.0 | The brightness of the glow while the cue holds. |
| Off | number 0.0..1.0 | NONE | 0.0 | The brightness of the glow while the cue does not hold. |
| Texture | non-empty string | NONE | absent | The texture of the glow. If the key is absent, it is the texture of the model with _e at the end of its name. |
| Spread | block Spread | NONE | absent | How the glow becomes weak along the bones. If the key is absent, all of it has the same brightness. |
| Band | block Band | NONE | absent | How much of the glow the eye and night vision see. |

## $.Effects.Cues.Cues[].Emissive.Spread: Spread

How the glow becomes weak along the bones.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Origin | model bone | NONE | absent | The bone where the glow is brightest. If the key is absent, it is the centre of the bones. |
| Falloff | number 0.0..1.0 | NONE | 0.38 | The part of the glow that is lost at the distance Reach. |
| Reach | number above 0 | PIXELS | absent | The distance for Falloff. If the key is absent, it is the farthest point of the bones. |

## $.Effects.Cues.Cues[].Emissive.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Effects.Cues.Cues[].Gain: Gain

A variable that changes the strength of a lamp, a glow or a sound.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Lag | number | SECONDS | 0.0 | The time in which the strength follows the variable. 0 follows it immediately. |
| Start | number | NONE | 0.0 | The value of the variable at which the strength is 0. |
| End | number | NONE | 1.0 | The value of the variable at which the strength is 1. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Effects.Cues.Cues[].Heat: Heat

Colours the glow by its temperature.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Temperature | number | CELSIUS | 500.0 | The temperature at full strength. |

## $.Effects.Cues.Cues[].Trail: Trail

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

## $.Effects.Cues.Cues[].Clip: Clip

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

## $.Effects.Cues.Cues[].Clip.Holds[]: Hold

What the limbs hold from one moment of the clip.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| At | number | SECONDS | required | The moment in the clip. |
| Duration | number | SECONDS | absent | The time to go to the hold. If the key is absent, it is the time of the parts menu or of the seat. |
| left_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_arm | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| left_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |
| right_leg | limb hold | NONE | absent | What this limb holds. "Off" lets go. |

## $.Effects.Cues.Cues[].Clip.Holds[].left_arm: limb hold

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

## $.Effects.Cues.Cues[].Clip.Holds[].right_arm: limb hold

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

## $.Effects.Cues.Cues[].Clip.Holds[].left_leg: limb hold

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

## $.Effects.Cues.Cues[].Clip.Holds[].right_leg: limb hold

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

## $.Effects.Cues.Cues[].Jolt[]: Jolt

A kick to a part that swings.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone to kick. It must have the motion "swing" and an Axis. |
| RotationRate | number | DEGREES_PER_SECOND | required | The speed of the kick. A positive value opens the hinge. |

## $.Effects.Cues.Cues[].Impulse: Impulse

A short push that moves bones. A bone reads it in Drive as impulse:<Name>.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Name | non-empty string | NONE | required | The name of the impulse. It has the form of a variable name. |
| Value | number | NONE | 1.0 | The value at the start. It goes down to 0. |
| Duration | number | SECONDS | 0.3 | The time in which the value goes down to 0. |

## $.Effects.Cues.Cues[].Throw: Throw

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

## $.Effects.Cues.Cues[].Set: Set

Puts the rows of a craft cue set in the place of this row.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | non-empty string | NONE | required | The id of the cue set, a file in data/<pack>/cue_sets/. |

## $.Effects.Variables{}: variable

One variable of the craft that the pack adds.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ValueKind | bool, number or state | NONE | required | The type of the value. |
| Values | list of string | NONE | absent | The values of a state, in order. A state must have them. |
| Initial | boolean, number or string | NONE | absent | The value at the start. If the key is absent, it is false, 0 or the first value of the state. |
| Sync | boolean | NONE | true | If it is true, the server sends the value to the players. |
| Save | boolean | NONE | true | If it is true, the world keeps the value. |

## Removed keys

- $.DisplayName: use General.Name
- $.Texture: use Model.Texture
- $.Bones: use Model.Bones
- $.Mechanisms: use Model.Mechanisms
- $.Collision: use Body.Collision
- $.Hull: use Body.Hull
- $.Anchor: use Body.Anchor
- $.Hp: use Body.Hull
- $.Camera: use Crew.Camera
- $.Devices: use Crew.Devices
- $.Seats: use Crew.Seats
- $.ChunkRadius: use Link.ChunkRadius
- $.RcsM2: use Link.CrossSection
- $.Attack: use Weapons.Attack
- $.FireControl: use Weapons.FireControl
- $.Mounts: use Weapons.Mounts
- $.Functions: use Use.Functions
- $.InteractZones: use Use.InteractZones
- $.Repair: use Use.Repair
- $.Cues: use Effects.Cues
- $.Variables: use Effects.Variables
- $.WreckTexture: delete this key. An object without health is the same object. Its picture is the texture with "_damaged" at the end of its name.
- $.Wreck: delete this key. An object without health is the same object. Its picture is the texture with "_damaged" at the end of its name.
- $.BaseWeightGrams: use Body.Collision.Groups[].Mass. A group without Bones is the rest of the hull
- $.Model.Bones[].GainDeg: use RotationGain
- $.Model.Bones[].GainPixels: use TranslationGain
- $.Model.Bones[].Joint.Kind: use Style
- $.Model.Bones[].Joint.MinDeg: use MinAngle
- $.Model.Bones[].Joint.MaxDeg: use MaxAngle
- $.Model.Bones[].Joint.MaxRateDegPerS: use MaxRate
- $.Model.Bones[].Joint.MaxTorqueNm: use MaxTorque
- $.Model.Bones[].Joint.MaxAccelDegPerS2: use MaxAcceleration
- $.Model.Bones[].Joint.Latch.AtDeg: use At
- $.Model.Bones[].Joint.Latch.WithinDeg: use Within
- $.Model.Bones[].Joint.Latch.HoldNm: use HoldTorque
- $.Model.Bones[].Joint.Latch.PopN: use ReleaseForce
- $.Model.Bones[].Joint.Raise.Zones[].FromDeg: use Start
- $.Model.Bones[].Joint.Raise.Zones[].ToDeg: use End
- $.Model.Bones[].Joint.Raise.Zones[].MinDeg: use MinAngle
- $.Model.Bones[].Follow.OffsetDeg: use AngleOffset
- $.Model.Bones[].Follow.MinDeg: use MinAngle
- $.Model.Bones[].Follow.MaxDeg: use MaxAngle
- $.Model.Bones[].Swing.Hz: use Frequency
- $.Model.Bones[].Swing.MaxDeg: use MaxAngle
- $.Model.Bones[].Swing.SideMaxDeg: use SideMax
- $.Model.Bones[].Swing.MinDeg: use MinAngle
- $.Model.Bones[].Detach.ShockN: use ShockForce
- $.Model.Bones[].Fade.AfterS: use Delay
- $.Model.Bones[].Fade.OverS: use Duration
- $.Model.Mechanisms[].Seconds: use Duration
- $.Model.Mechanisms[].Events: use "Cues" of the craft: {"When": {"mech.<id>.phase": {"Min": <at>}}, "Particles": [...], "Sound": {...}}.
- $.Model.Mechanisms[].Keys{}.Deg: use Angle
- $.Model.Mechanisms[].Keys{}.Px: use Position
- $.Model.Mechanisms[].Triggers[].Kind: use "When". For example: action -> {"key.<id>": true}, fire_control -> {"fire_mode": "<MODE>"} or {"weapon": "<mount id>"}, interact -> {"zone": "<zone id>"}, link_failsafe -> {"link_lost": true}.
- $.Model.Mechanisms[].Triggers[].Match: use "When". For example: action -> {"key.<id>": true}, fire_control -> {"fire_mode": "<MODE>"} or {"weapon": "<mount id>"}, interact -> {"zone": "<zone id>"}, link_failsafe -> {"link_lost": true}.
- $.Model.Layers[].Mount: use Model.Layers of the round
- $.Body.Collision.BoneMass: use Groups[]: Mass, CenterOfMass, Friction
- $.Body.Collision.PartHp: use Groups[]: Health
- $.Body.Collision.WeatherCover: use Groups[]: Cover, SplashSpeed
- $.Body.Collision.KeyedBones: use Groups[]: Keyed
- $.Body.Collision.ArmorRicochetDeg: use Ricochet of an armour class, and write "Armor": "<id>".
- $.Body.Collision.ArmorOvermatch: delete this key. A round of the class of the part, or of a higher class, damages the part.
- $.Body.Collision.ArmorCladding: give each cover bone's group its class: "Armor": "<armor class id>".
- $.Body.Hull.FromParts: use Body.Collision.Groups[].Damage
- $.Body.Hull.Hp: use Health
- $.Body.Hull.Regeneration.DelaySeconds: use Delay
- $.Body.Hull.Regeneration.FullSeconds: use FullDuration
- $.Body.Hull.Crash.WreckBlast: use "NoHealthBlast"
- $.Body.Anchor.BreakForceN: use BreakForce
- $.Body.Anchor.BreakTorqueNm: use BreakTorque
- $.Crew.Camera.CamFwd: use Crew.Camera.Bone, a bone of the model at the position of the eye.
- $.Crew.Camera.CamUp: use Crew.Camera.Bone, a bone of the model at the position of the eye.
- $.Crew.Camera.CamSide: use Crew.Camera.Bone, a bone of the model at the position of the eye.
- $.Crew.Camera.ShowOsd: use Crew.Camera.Interface. If it is absent, there is no interface.
- $.Crew.Camera.OsdProfile: use Crew.Camera.Interface, the id of a file in data/<pack>/interfaces/. Renderer max7456 is a "cells" layer, zala is a "vector" layer.
- $.Crew.Camera.FovDegrees: use FieldOfView
- $.Crew.Camera.AimSeconds: use Aim
- $.Crew.Camera.ThermalToggle: use Crew.Camera.Sensors: {"Availability": "toggle"}.
- $.Crew.Camera.Thermal: use Crew.Camera.Sensors: {"Availability": "off|toggle|only", "Ids": ["mcs:thermal"]}.
- $.Crew.Camera.ThermalZoom: use Crew.Camera.Sensors.Zoom.
- $.Crew.Camera.ThermalAimZoom: use Crew.Camera.Sensors.AimZoom.
- $.Crew.Camera.GimbalLimits.YawLeftDeg: use YawLeft
- $.Crew.Camera.GimbalLimits.YawRightDeg: use YawRight
- $.Crew.Camera.GimbalLimits.PitchUpDeg: use PitchUp
- $.Crew.Camera.GimbalLimits.PitchDownDeg: use PitchDown
- $.Crew.Camera.Tilt.YawLeftDeg: use YawLeft
- $.Crew.Camera.Tilt.YawRightDeg: use YawRight
- $.Crew.Camera.Tilt.PitchUpDeg: use PitchUp
- $.Crew.Camera.Tilt.PitchDownDeg: use PitchDown
- $.Crew.Camera.Lens.Depth: use ApparentFieldOfView or FieldStop to set the field
- $.Crew.Camera.Lens.EyeBox: use EyePupil to set how far the eye can move
- $.Crew.Camera.Lens.Kind: use Window true, ExitPupil false, ReticleBlend LIGHT and PictureMargin 1.575 for a reflex window
- $.Crew.Camera.Lens.Blend: delete this key, because every lens fades in when the player aims
- $.Crew.Camera.Lens.ApparentFovDeg: use ApparentFieldOfView
- $.Crew.Camera.Lens.EyePupilMm: use EyePupil
- $.Crew.Camera.Lens.ObjectiveMm: use ObjectiveSize
- $.Crew.Camera.Lens.PipMargin: use PictureMargin
- $.Crew.Camera.Lens.SensorPx: use SensorSize
- $.Crew.Camera.Lens.Dot.Moa: use Angle
- $.Crew.Camera.Lens.Dot.GlowMoa: use GlowAngle
- $.Crew.Camera.Lens.Dot.MinPx: use MinSize
- $.Crew.Camera.Lens.Dot.GlowMinPx: use GlowMin
- $.Crew.Camera.Lens.Dot.Ring.Moa: use Angle
- $.Crew.Camera.Lens.Dot.Ring.WidthMoa: use Width
- $.Crew.Camera.Lens.Dot.Ring.Ticks: use Marks
- $.Crew.Camera.Lens.Dot.Ring.TickMoa: use TickAngle
- $.Crew.Camera.Lens.Dot.Ring.TickWidthMoa: use TickWidth
- $.Crew.Camera.Lens.Dot.Ring.GapMoa: use GapAngle
- $.Crew.Camera.Lens.Dot.Marks.Rows[].Kind: use Shape
- $.Crew.Camera.Lens.Dot.Marks.Rows[].From: use Start
- $.Crew.Camera.Lens.Dot.Marks.Rows[].To: use End
- $.Crew.Camera.Lens.Dot.Marks.Rangefinder.Rows[].Kind: use Shape
- $.Crew.Camera.Lens.Dot.Marks.Rangefinder.Rows[].From: use Start
- $.Crew.Camera.Lens.Dot.Marks.Rangefinder.Rows[].To: use End
- $.Crew.Camera.Sensors.Mode: use Availability
- $.Crew.Seats[].Pose: moved into the model: pose the player bones under the seat bone
- $.Crew.Seats[].Grips: use "Limbs" ("Holds" by limb, "Rim", "Reach")
- $.Crew.Seats[].Zone: use Group
- $.Crew.Seats[].EnclosedGainHf: use EnclosedHighGain
- $.Crew.Seats[].ExitSeconds: use ExitDuration
- $.Crew.Seats[].Camera.CamFwd: use Crew.Camera.Bone, a bone of the model at the position of the eye.
- $.Crew.Seats[].Camera.CamUp: use Crew.Camera.Bone, a bone of the model at the position of the eye.
- $.Crew.Seats[].Camera.CamSide: use Crew.Camera.Bone, a bone of the model at the position of the eye.
- $.Crew.Seats[].Camera.ShowOsd: use Crew.Camera.Interface. If it is absent, there is no interface.
- $.Crew.Seats[].Camera.OsdProfile: use Crew.Camera.Interface, the id of a file in data/<pack>/interfaces/. Renderer max7456 is a "cells" layer, zala is a "vector" layer.
- $.Crew.Seats[].Camera.FovDegrees: use FieldOfView
- $.Crew.Seats[].Camera.AimSeconds: use Aim
- $.Crew.Seats[].Camera.ThermalToggle: use Crew.Camera.Sensors: {"Availability": "toggle"}.
- $.Crew.Seats[].Camera.Thermal: use Crew.Camera.Sensors: {"Availability": "off|toggle|only", "Ids": ["mcs:thermal"]}.
- $.Crew.Seats[].Camera.ThermalZoom: use Crew.Camera.Sensors.Zoom.
- $.Crew.Seats[].Camera.ThermalAimZoom: use Crew.Camera.Sensors.AimZoom.
- $.Crew.Seats[].Camera.GimbalLimits.YawLeftDeg: use YawLeft
- $.Crew.Seats[].Camera.GimbalLimits.YawRightDeg: use YawRight
- $.Crew.Seats[].Camera.GimbalLimits.PitchUpDeg: use PitchUp
- $.Crew.Seats[].Camera.GimbalLimits.PitchDownDeg: use PitchDown
- $.Crew.Seats[].Camera.Tilt.YawLeftDeg: use YawLeft
- $.Crew.Seats[].Camera.Tilt.YawRightDeg: use YawRight
- $.Crew.Seats[].Camera.Tilt.PitchUpDeg: use PitchUp
- $.Crew.Seats[].Camera.Tilt.PitchDownDeg: use PitchDown
- $.Crew.Seats[].Camera.Lens.Depth: use ApparentFieldOfView or FieldStop to set the field
- $.Crew.Seats[].Camera.Lens.EyeBox: use EyePupil to set how far the eye can move
- $.Crew.Seats[].Camera.Lens.Kind: use Window true, ExitPupil false, ReticleBlend LIGHT and PictureMargin 1.575 for a reflex window
- $.Crew.Seats[].Camera.Lens.Blend: delete this key, because every lens fades in when the player aims
- $.Crew.Seats[].Camera.Lens.ApparentFovDeg: use ApparentFieldOfView
- $.Crew.Seats[].Camera.Lens.EyePupilMm: use EyePupil
- $.Crew.Seats[].Camera.Lens.ObjectiveMm: use ObjectiveSize
- $.Crew.Seats[].Camera.Lens.PipMargin: use PictureMargin
- $.Crew.Seats[].Camera.Lens.SensorPx: use SensorSize
- $.Crew.Seats[].Camera.Lens.Dot.Moa: use Angle
- $.Crew.Seats[].Camera.Lens.Dot.GlowMoa: use GlowAngle
- $.Crew.Seats[].Camera.Lens.Dot.MinPx: use MinSize
- $.Crew.Seats[].Camera.Lens.Dot.GlowMinPx: use GlowMin
- $.Crew.Seats[].Camera.Lens.Dot.Ring.Moa: use Angle
- $.Crew.Seats[].Camera.Lens.Dot.Ring.WidthMoa: use Width
- $.Crew.Seats[].Camera.Lens.Dot.Ring.Ticks: use Marks
- $.Crew.Seats[].Camera.Lens.Dot.Ring.TickMoa: use TickAngle
- $.Crew.Seats[].Camera.Lens.Dot.Ring.TickWidthMoa: use TickWidth
- $.Crew.Seats[].Camera.Lens.Dot.Ring.GapMoa: use GapAngle
- $.Crew.Seats[].Camera.Lens.Dot.Marks.Rows[].Kind: use Shape
- $.Crew.Seats[].Camera.Lens.Dot.Marks.Rows[].From: use Start
- $.Crew.Seats[].Camera.Lens.Dot.Marks.Rows[].To: use End
- $.Crew.Seats[].Camera.Lens.Dot.Marks.Rangefinder.Rows[].Kind: use Shape
- $.Crew.Seats[].Camera.Lens.Dot.Marks.Rangefinder.Rows[].From: use Start
- $.Crew.Seats[].Camera.Lens.Dot.Marks.Rangefinder.Rows[].To: use End
- $.Crew.Seats[].Camera.Sensors.Mode: use Availability
- $.Crew.Seats[].Limbs.Holds.left_arm.DepthPx: use Depth
- $.Crew.Seats[].Limbs.Holds.left_arm.SlidePx: use Slide
- $.Crew.Seats[].Limbs.Holds.left_arm.PalmDeg: use Palm
- $.Crew.Seats[].Limbs.Holds.right_arm.DepthPx: use Depth
- $.Crew.Seats[].Limbs.Holds.right_arm.SlidePx: use Slide
- $.Crew.Seats[].Limbs.Holds.right_arm.PalmDeg: use Palm
- $.Crew.Seats[].Limbs.Holds.left_leg.DepthPx: use Depth
- $.Crew.Seats[].Limbs.Holds.left_leg.SlidePx: use Slide
- $.Crew.Seats[].Limbs.Holds.left_leg.PalmDeg: use Palm
- $.Crew.Seats[].Limbs.Holds.right_leg.DepthPx: use Depth
- $.Crew.Seats[].Limbs.Holds.right_leg.SlidePx: use Slide
- $.Crew.Seats[].Limbs.Holds.right_leg.PalmDeg: use Palm
- $.Crew.Seats[].Limbs.Rim.Regrip.UpDeg: use Up
- $.Crew.Seats[].Limbs.Rim.Regrip.DownDeg: use Down
- $.Crew.Seats[].Limbs.Rim.Regrip.Seconds: use Duration
- $.Crew.Seats[].Limbs.Rim.Regrip.LiftPx: use Lift
- $.Crew.Seats[].Limbs.Rim.Regrip.CentreDeg: use Centre
- $.Crew.Seats[].Limbs.Reach.OutSeconds: use OutDuration
- $.Crew.Seats[].Limbs.Reach.HoldSeconds: use HoldDuration
- $.Crew.Seats[].Limbs.Reach.BackSeconds: use Back
- $.Crew.Seats[].Limbs.Reach.TwistSeconds: use TwistDuration
- $.Crew.Seats[].Limbs.Reach.ArcPx: use Arc
- $.Crew.Seats[].Limbs.Reach.DepthPx: use Depth
- $.Crew.Seats[].Limbs.Reach.SlidePx: use Slide
- $.Crew.Seats[].Limbs.Reach.TwistDeg: use TwistAngle
- $.Crew.Seats[].Limbs.Reach.PushPx: use Push
- $.Weapons.Attack.Attack[].Item.Kind: use Category
- $.Weapons.FireControl.PositionErrorM: use RangeError and AngleError
- $.Weapons.FireControl.StandoffM: use Standoff
- $.Weapons.FireControl.StandoffStepM: use StandoffStep
- $.Weapons.FireControl.LayToleranceDeg: use LayTolerance
- $.Weapons.FireControl.FovDeg: use FieldOfView
- $.Weapons.FireControl.RangeM: use Range
- $.Weapons.FireControl.CoastSeconds: use Coast
- $.Weapons.FireControl.RangeErrorM: use RangeError
- $.Weapons.FireControl.AngleErrorMrad: use AngleError
- $.Weapons.FireControl.MinSizeM: use MinSize
- $.Weapons.FireControl.OrderSeconds: use Suppress.Order
- $.Weapons.FireControl.HoldMaxRounds: use Suppress.HoldMaxRounds
- $.Weapons.FireControl.Suppress.PauseSeconds: use Pause
- $.Weapons.FireControl.Suppress.SpreadMrad: use Spread
- $.Weapons.FireControl.Suppress.OrderSeconds: use Order
- $.Weapons.Mounts[].FireSound: use Cues with Sound.Layers
- $.Weapons.Mounts[].HideBones: use Model.HideBones of the round
- $.Weapons.Mounts[].MuzzleFlash: use Cues with Particles
- $.Weapons.Mounts[].MuzzleFlashFrom: use Cues with From
- $.Weapons.Mounts[].Requires: use When
- $.Weapons.Mounts[].SpinUpSeconds: use SpinUp
- $.Weapons.Mounts[].SpinDownSeconds: use SpinDown
- $.Weapons.Mounts[].Texture: use Model.Texture
- $.Weapons.Mounts[].Points[].FirePos: use FirePosition
- $.Weapons.Mounts[].Points[].Magazine.Reload.Seconds: use Duration
- $.Weapons.Mounts[].Points[].Magazine.Reload.EmptySeconds: use EmptyDuration
- $.Weapons.Mounts[].Points[].Magazine.Reload.RoundSeconds: use RoundDuration
- $.Weapons.Mounts[].Points[].Magazine.Reload.TailSeconds: use Tail
- $.Weapons.Mounts[].Points[].Magazine.Reload.Variants[].Seconds: use Duration
- $.Weapons.Mounts[].Model.Layers[].Mount: use Model.Layers of the round
- $.Weapons.Mounts[].Cues.Cues[].Include: use Set.From
- $.Weapons.Mounts[].Cues.Cues[].Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].Distance: use Spacing
- $.Weapons.Mounts[].Cues.Cues[].Particles[].IsBright: use Bright
- $.Weapons.Mounts[].Cues.Cues[].Particles[].IsBlended: use Blended
- $.Weapons.Mounts[].Cues.Cues[].Particles[].Pos: use Position
- $.Weapons.Mounts[].Cues.Cues[].Particles[].Rot: use Rotation
- $.Weapons.Mounts[].Cues.Cues[].Particles[].RotationRandomness: use RotationVariation
- $.Weapons.Mounts[].Cues.Cues[].Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Weapons.Mounts[].Cues.Cues[].Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Weapons.Mounts[].Cues.Cues[].Particles[].SubParticles: not supported; list the particles in the cue
- $.Weapons.Mounts[].Cues.Cues[].Particles[].VelocityVector: use StartVelocity
- $.Weapons.Mounts[].Cues.Cues[].Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Weapons.Mounts[].Cues.Cues[].Particles[].SpreadFactorVertical: use VelocityVariation
- $.Weapons.Mounts[].Cues.Cues[].Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Weapons.Mounts[].Cues.Cues[].Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Weapons.Mounts[].Cues.Cues[].Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Weapons.Mounts[].Cues.Cues[].Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Weapons.Mounts[].Cues.Cues[].Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Weapons.Mounts[].Cues.Cues[].Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Weapons.Mounts[].Cues.Cues[].Sound.SoundId: use Sample
- $.Weapons.Mounts[].Cues.Cues[].Sound.Mode: use Mix
- $.Weapons.Mounts[].Cues.Cues[].Sound.StartTime: use StartDuration
- $.Weapons.Mounts[].Cues.Cues[].Sound.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Weapons.Mounts[].Cues.Cues[].Sound.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Layers[].SoundId: use Sample
- $.Weapons.Mounts[].Cues.Cues[].Sound.Layers[].Rpm: use SpeedBand
- $.Weapons.Mounts[].Cues.Cues[].Sound.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.SoundId: use Sample
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.StartTime: use StartDuration
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Layers[].SoundId: use Sample
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Layers[].Rpm: use SpeedBand
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Heat.GainDb: use Gain
- $.Weapons.Mounts[].Cues.Cues[].Sound.Heat.BrightDb: use Brightness
- $.Weapons.Mounts[].Cues.Cues[].Sound.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Weapons.Mounts[].Cues.Cues[].Sound.Heat.Level.From: use Start
- $.Weapons.Mounts[].Cues.Cues[].Sound.Heat.Level.To: use End
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Pitch: use Movement.Pitch
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Yaw: use Movement.Yaw
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Roll: use Movement.Roll
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Frequency: use Movement.Frequency
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Hold: use Movement.Hold
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Decay: use Movement.Decay
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Damping: use Movement.Damping
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Random: use Movement.Random
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Inside: use Falloff.Inside
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Loudness: use Falloff.Loudness
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Radius: use Falloff.Radius
- $.Weapons.Mounts[].Cues.Cues[].Shake[].Reach: use Falloff.Reach
- $.Weapons.Mounts[].Cues.Cues[].Glare.Recover: delete this key. A shot makes the picture dark for one frame
- $.Weapons.Mounts[].Cues.Cues[].Glare.Frames: delete this key. A shot makes the picture dark for one frame
- $.Weapons.Mounts[].Cues.Cues[].Light.Laser.Mrad: use Divergence, degrees (Mrad x 0.0573)
- $.Weapons.Mounts[].Cues.Cues[].Light.Laser.MinPx: use MinSize
- $.Weapons.Mounts[].Cues.Cues[].Light.Laser.DotPx: use DotSize
- $.Weapons.Mounts[].Cues.Cues[].Light.Laser.GlareDeg: use Glare
- $.Weapons.Mounts[].Cues.Cues[].Light.Laser.Dot.CorePx: use CoreSize
- $.Weapons.Mounts[].Cues.Cues[].Light.Laser.Dot.GlowPx: use GlowSize
- $.Weapons.Mounts[].Cues.Cues[].Light.Laser.Dot.RingPx: use RingSize
- $.Weapons.Mounts[].Cues.Cues[].Emissive.Spread.From: use Origin
- $.Weapons.Mounts[].Cues.Cues[].Gain.From: use Start
- $.Weapons.Mounts[].Cues.Cues[].Gain.To: use End
- $.Weapons.Mounts[].Cues.Cues[].Heat.TemperatureC: use Temperature
- $.Weapons.Mounts[].Cues.Cues[].Trail.LifeSeconds: use Lifetime
- $.Weapons.Mounts[].Cues.Cues[].Trail.WidthPx: use Width
- $.Weapons.Mounts[].Cues.Cues[].Trail.FadeInBlocks: use FadeInDistance
- $.Weapons.Mounts[].Cues.Cues[].Trail.StepBlocks: use Spacing
- $.Weapons.Mounts[].Cues.Cues[].Clip.Speed: use SpeedScale
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].Seconds: use Duration
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].left_arm.DepthPx: use Depth
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].left_arm.SlidePx: use Slide
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].left_arm.PalmDeg: use Palm
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].right_arm.DepthPx: use Depth
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].right_arm.SlidePx: use Slide
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].right_arm.PalmDeg: use Palm
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].left_leg.DepthPx: use Depth
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].left_leg.SlidePx: use Slide
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].left_leg.PalmDeg: use Palm
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].right_leg.DepthPx: use Depth
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].right_leg.SlidePx: use Slide
- $.Weapons.Mounts[].Cues.Cues[].Clip.Holds[].right_leg.PalmDeg: use Palm
- $.Weapons.Mounts[].Cues.Cues[].Jolt[].DegPerS: use RotationRate
- $.Weapons.Mounts[].Cues.Cues[].Impulse.Seconds: use Duration
- $.Weapons.Mounts[].Cues.Cues[].Throw.Rot: use Rotation
- $.Weapons.Mounts[].Cues.Cues[].Throw.RotRandom: use RotationVariation
- $.Weapons.Mounts[].Cues.Cues[].Throw.Seconds: use Duration
- $.Weapons.Mounts[].Cues.Cues[].Throw.FadeSeconds: use FadeDuration
- $.Weapons.Mounts[].Launch.EnergyJ: use Energy
- $.Weapons.Mounts[].Launch.RecoilNs: use Recoil
- $.Weapons.Mounts[].Heat.SpreadDeg: use SpreadAngle
- $.Use.Functions[][Type=launch].Accel: use Acceleration
- $.Use.Functions[][Type=launch].Ticks: use Duration
- $.Use.Functions[][Type=launch].Function: use Type
- $.Use.Functions[][Type=charge].Function: use Type
- $.Use.InteractZones[].Content: use "Rows" (engine presets: mcs:battery, mcs:remote, mcs:goggles, mcs:rounds, mcs:fuel, mcs:planner, mcs:pod, mcs:pickup, mcs:mount_point, mcs:mount_group, mcs:propeller, mcs:object_service, mcs:magazine, mcs:tow_hook, mcs:mechanism)
- $.Use.InteractZones[].Text: write it as "Header": [{"Label": ...}]
- $.Use.InteractZones[].TwistDeg: use Reach.TwistAngle
- $.Use.InteractZones[].RequiredItems: use Item in each row
- $.Use.InteractZones[].Name: use Label and write the shown text, not a language key: {"en": "Left door", "ru": "Левая дверь"}
- $.Use.InteractZones[].Rows[].Row: write "mcs:pickup" or another preset id in Rows
- $.Use.InteractZones[].Rows[].Ticks: use Segments
- $.Use.InteractZones[].Rows[].Item.Kind: use Category
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].Distance: use Spacing
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].IsBright: use Bright
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].IsBlended: use Blended
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].Pos: use Position
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].Rot: use Rotation
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].RotationRandomness: use RotationVariation
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].SubParticles: not supported; list the particles in the cue
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].VelocityVector: use StartVelocity
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].SpreadFactorVertical: use VelocityVariation
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Start.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Mode: use Mix
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.StartTime: use StartDuration
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Layers[].SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Layers[].Rpm: use SpeedBand
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.StartTime: use StartDuration
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Layers[].SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Layers[].Rpm: use SpeedBand
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Heat.GainDb: use Gain
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Heat.BrightDb: use Brightness
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Heat.Level.From: use Start
- $.Use.InteractZones[].Rows[].Cues.Start.Sound.Heat.Level.To: use End
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Pitch: use Movement.Pitch
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Yaw: use Movement.Yaw
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Roll: use Movement.Roll
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Frequency: use Movement.Frequency
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Hold: use Movement.Hold
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Decay: use Movement.Decay
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Damping: use Movement.Damping
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Random: use Movement.Random
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Inside: use Falloff.Inside
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Loudness: use Falloff.Loudness
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Radius: use Falloff.Radius
- $.Use.InteractZones[].Rows[].Cues.Start.Shake[].Reach: use Falloff.Reach
- $.Use.InteractZones[].Rows[].Cues.Start.Glare.Recover: delete this key. A shot makes the picture dark for one frame
- $.Use.InteractZones[].Rows[].Cues.Start.Glare.Frames: delete this key. A shot makes the picture dark for one frame
- $.Use.InteractZones[].Rows[].Cues.Start.Light.Laser.Mrad: use Divergence, degrees (Mrad x 0.0573)
- $.Use.InteractZones[].Rows[].Cues.Start.Light.Laser.MinPx: use MinSize
- $.Use.InteractZones[].Rows[].Cues.Start.Light.Laser.DotPx: use DotSize
- $.Use.InteractZones[].Rows[].Cues.Start.Light.Laser.GlareDeg: use Glare
- $.Use.InteractZones[].Rows[].Cues.Start.Light.Laser.Dot.CorePx: use CoreSize
- $.Use.InteractZones[].Rows[].Cues.Start.Light.Laser.Dot.GlowPx: use GlowSize
- $.Use.InteractZones[].Rows[].Cues.Start.Light.Laser.Dot.RingPx: use RingSize
- $.Use.InteractZones[].Rows[].Cues.Start.Emissive.Spread.From: use Origin
- $.Use.InteractZones[].Rows[].Cues.Start.Gain.From: use Start
- $.Use.InteractZones[].Rows[].Cues.Start.Gain.To: use End
- $.Use.InteractZones[].Rows[].Cues.Start.Heat.TemperatureC: use Temperature
- $.Use.InteractZones[].Rows[].Cues.Start.Trail.LifeSeconds: use Lifetime
- $.Use.InteractZones[].Rows[].Cues.Start.Trail.WidthPx: use Width
- $.Use.InteractZones[].Rows[].Cues.Start.Trail.FadeInBlocks: use FadeInDistance
- $.Use.InteractZones[].Rows[].Cues.Start.Trail.StepBlocks: use Spacing
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Speed: use SpeedScale
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].left_arm.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].left_arm.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].left_arm.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].right_arm.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].right_arm.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].right_arm.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].left_leg.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].left_leg.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].left_leg.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].right_leg.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].right_leg.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Start.Clip.Holds[].right_leg.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Start.Jolt[].DegPerS: use RotationRate
- $.Use.InteractZones[].Rows[].Cues.Start.Impulse.Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Start.Throw.Rot: use Rotation
- $.Use.InteractZones[].Rows[].Cues.Start.Throw.RotRandom: use RotationVariation
- $.Use.InteractZones[].Rows[].Cues.Start.Throw.Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Start.Throw.FadeSeconds: use FadeDuration
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].Distance: use Spacing
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].IsBright: use Bright
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].IsBlended: use Blended
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].Pos: use Position
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].Rot: use Rotation
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].RotationRandomness: use RotationVariation
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].SubParticles: not supported; list the particles in the cue
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].VelocityVector: use StartVelocity
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].SpreadFactorVertical: use VelocityVariation
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Hold.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Mode: use Mix
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.StartTime: use StartDuration
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Layers[].SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Layers[].Rpm: use SpeedBand
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.StartTime: use StartDuration
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Layers[].SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Layers[].Rpm: use SpeedBand
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Heat.GainDb: use Gain
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Heat.BrightDb: use Brightness
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Heat.Level.From: use Start
- $.Use.InteractZones[].Rows[].Cues.Hold.Sound.Heat.Level.To: use End
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Pitch: use Movement.Pitch
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Yaw: use Movement.Yaw
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Roll: use Movement.Roll
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Frequency: use Movement.Frequency
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Hold: use Movement.Hold
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Decay: use Movement.Decay
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Damping: use Movement.Damping
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Random: use Movement.Random
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Inside: use Falloff.Inside
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Loudness: use Falloff.Loudness
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Radius: use Falloff.Radius
- $.Use.InteractZones[].Rows[].Cues.Hold.Shake[].Reach: use Falloff.Reach
- $.Use.InteractZones[].Rows[].Cues.Hold.Glare.Recover: delete this key. A shot makes the picture dark for one frame
- $.Use.InteractZones[].Rows[].Cues.Hold.Glare.Frames: delete this key. A shot makes the picture dark for one frame
- $.Use.InteractZones[].Rows[].Cues.Hold.Light.Laser.Mrad: use Divergence, degrees (Mrad x 0.0573)
- $.Use.InteractZones[].Rows[].Cues.Hold.Light.Laser.MinPx: use MinSize
- $.Use.InteractZones[].Rows[].Cues.Hold.Light.Laser.DotPx: use DotSize
- $.Use.InteractZones[].Rows[].Cues.Hold.Light.Laser.GlareDeg: use Glare
- $.Use.InteractZones[].Rows[].Cues.Hold.Light.Laser.Dot.CorePx: use CoreSize
- $.Use.InteractZones[].Rows[].Cues.Hold.Light.Laser.Dot.GlowPx: use GlowSize
- $.Use.InteractZones[].Rows[].Cues.Hold.Light.Laser.Dot.RingPx: use RingSize
- $.Use.InteractZones[].Rows[].Cues.Hold.Emissive.Spread.From: use Origin
- $.Use.InteractZones[].Rows[].Cues.Hold.Gain.From: use Start
- $.Use.InteractZones[].Rows[].Cues.Hold.Gain.To: use End
- $.Use.InteractZones[].Rows[].Cues.Hold.Heat.TemperatureC: use Temperature
- $.Use.InteractZones[].Rows[].Cues.Hold.Trail.LifeSeconds: use Lifetime
- $.Use.InteractZones[].Rows[].Cues.Hold.Trail.WidthPx: use Width
- $.Use.InteractZones[].Rows[].Cues.Hold.Trail.FadeInBlocks: use FadeInDistance
- $.Use.InteractZones[].Rows[].Cues.Hold.Trail.StepBlocks: use Spacing
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Speed: use SpeedScale
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].left_arm.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].left_arm.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].left_arm.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].right_arm.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].right_arm.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].right_arm.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].left_leg.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].left_leg.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].left_leg.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].right_leg.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].right_leg.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Hold.Clip.Holds[].right_leg.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Hold.Jolt[].DegPerS: use RotationRate
- $.Use.InteractZones[].Rows[].Cues.Hold.Impulse.Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Hold.Throw.Rot: use Rotation
- $.Use.InteractZones[].Rows[].Cues.Hold.Throw.RotRandom: use RotationVariation
- $.Use.InteractZones[].Rows[].Cues.Hold.Throw.Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Hold.Throw.FadeSeconds: use FadeDuration
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].Distance: use Spacing
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].IsBright: use Bright
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].IsBlended: use Blended
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].Pos: use Position
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].Rot: use Rotation
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].RotationRandomness: use RotationVariation
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].SubParticles: not supported; list the particles in the cue
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].VelocityVector: use StartVelocity
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].SpreadFactorVertical: use VelocityVariation
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Stop.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Mode: use Mix
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.StartTime: use StartDuration
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Layers[].SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Layers[].Rpm: use SpeedBand
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.StartTime: use StartDuration
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Layers[].SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Layers[].Rpm: use SpeedBand
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Heat.GainDb: use Gain
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Heat.BrightDb: use Brightness
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Heat.Level.From: use Start
- $.Use.InteractZones[].Rows[].Cues.Stop.Sound.Heat.Level.To: use End
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Pitch: use Movement.Pitch
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Yaw: use Movement.Yaw
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Roll: use Movement.Roll
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Frequency: use Movement.Frequency
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Hold: use Movement.Hold
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Decay: use Movement.Decay
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Damping: use Movement.Damping
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Random: use Movement.Random
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Inside: use Falloff.Inside
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Loudness: use Falloff.Loudness
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Radius: use Falloff.Radius
- $.Use.InteractZones[].Rows[].Cues.Stop.Shake[].Reach: use Falloff.Reach
- $.Use.InteractZones[].Rows[].Cues.Stop.Glare.Recover: delete this key. A shot makes the picture dark for one frame
- $.Use.InteractZones[].Rows[].Cues.Stop.Glare.Frames: delete this key. A shot makes the picture dark for one frame
- $.Use.InteractZones[].Rows[].Cues.Stop.Light.Laser.Mrad: use Divergence, degrees (Mrad x 0.0573)
- $.Use.InteractZones[].Rows[].Cues.Stop.Light.Laser.MinPx: use MinSize
- $.Use.InteractZones[].Rows[].Cues.Stop.Light.Laser.DotPx: use DotSize
- $.Use.InteractZones[].Rows[].Cues.Stop.Light.Laser.GlareDeg: use Glare
- $.Use.InteractZones[].Rows[].Cues.Stop.Light.Laser.Dot.CorePx: use CoreSize
- $.Use.InteractZones[].Rows[].Cues.Stop.Light.Laser.Dot.GlowPx: use GlowSize
- $.Use.InteractZones[].Rows[].Cues.Stop.Light.Laser.Dot.RingPx: use RingSize
- $.Use.InteractZones[].Rows[].Cues.Stop.Emissive.Spread.From: use Origin
- $.Use.InteractZones[].Rows[].Cues.Stop.Gain.From: use Start
- $.Use.InteractZones[].Rows[].Cues.Stop.Gain.To: use End
- $.Use.InteractZones[].Rows[].Cues.Stop.Heat.TemperatureC: use Temperature
- $.Use.InteractZones[].Rows[].Cues.Stop.Trail.LifeSeconds: use Lifetime
- $.Use.InteractZones[].Rows[].Cues.Stop.Trail.WidthPx: use Width
- $.Use.InteractZones[].Rows[].Cues.Stop.Trail.FadeInBlocks: use FadeInDistance
- $.Use.InteractZones[].Rows[].Cues.Stop.Trail.StepBlocks: use Spacing
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Speed: use SpeedScale
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].left_arm.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].left_arm.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].left_arm.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].right_arm.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].right_arm.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].right_arm.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].left_leg.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].left_leg.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].left_leg.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].right_leg.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].right_leg.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Stop.Clip.Holds[].right_leg.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Stop.Jolt[].DegPerS: use RotationRate
- $.Use.InteractZones[].Rows[].Cues.Stop.Impulse.Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Stop.Throw.Rot: use Rotation
- $.Use.InteractZones[].Rows[].Cues.Stop.Throw.RotRandom: use RotationVariation
- $.Use.InteractZones[].Rows[].Cues.Stop.Throw.Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Stop.Throw.FadeSeconds: use FadeDuration
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].Distance: use Spacing
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].IsBright: use Bright
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].IsBlended: use Blended
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].Pos: use Position
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].Rot: use Rotation
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].RotationRandomness: use RotationVariation
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].SubParticles: not supported; list the particles in the cue
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].VelocityVector: use StartVelocity
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].SpreadFactorVertical: use VelocityVariation
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Done.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Mode: use Mix
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.StartTime: use StartDuration
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Layers[].SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Layers[].Rpm: use SpeedBand
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.StartTime: use StartDuration
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Layers[].SoundId: use Sample
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Layers[].Rpm: use SpeedBand
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Heat.GainDb: use Gain
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Heat.BrightDb: use Brightness
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Heat.Level.From: use Start
- $.Use.InteractZones[].Rows[].Cues.Done.Sound.Heat.Level.To: use End
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Pitch: use Movement.Pitch
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Yaw: use Movement.Yaw
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Roll: use Movement.Roll
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Frequency: use Movement.Frequency
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Hold: use Movement.Hold
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Decay: use Movement.Decay
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Damping: use Movement.Damping
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Random: use Movement.Random
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Inside: use Falloff.Inside
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Loudness: use Falloff.Loudness
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Radius: use Falloff.Radius
- $.Use.InteractZones[].Rows[].Cues.Done.Shake[].Reach: use Falloff.Reach
- $.Use.InteractZones[].Rows[].Cues.Done.Glare.Recover: delete this key. A shot makes the picture dark for one frame
- $.Use.InteractZones[].Rows[].Cues.Done.Glare.Frames: delete this key. A shot makes the picture dark for one frame
- $.Use.InteractZones[].Rows[].Cues.Done.Light.Laser.Mrad: use Divergence, degrees (Mrad x 0.0573)
- $.Use.InteractZones[].Rows[].Cues.Done.Light.Laser.MinPx: use MinSize
- $.Use.InteractZones[].Rows[].Cues.Done.Light.Laser.DotPx: use DotSize
- $.Use.InteractZones[].Rows[].Cues.Done.Light.Laser.GlareDeg: use Glare
- $.Use.InteractZones[].Rows[].Cues.Done.Light.Laser.Dot.CorePx: use CoreSize
- $.Use.InteractZones[].Rows[].Cues.Done.Light.Laser.Dot.GlowPx: use GlowSize
- $.Use.InteractZones[].Rows[].Cues.Done.Light.Laser.Dot.RingPx: use RingSize
- $.Use.InteractZones[].Rows[].Cues.Done.Emissive.Spread.From: use Origin
- $.Use.InteractZones[].Rows[].Cues.Done.Gain.From: use Start
- $.Use.InteractZones[].Rows[].Cues.Done.Gain.To: use End
- $.Use.InteractZones[].Rows[].Cues.Done.Heat.TemperatureC: use Temperature
- $.Use.InteractZones[].Rows[].Cues.Done.Trail.LifeSeconds: use Lifetime
- $.Use.InteractZones[].Rows[].Cues.Done.Trail.WidthPx: use Width
- $.Use.InteractZones[].Rows[].Cues.Done.Trail.FadeInBlocks: use FadeInDistance
- $.Use.InteractZones[].Rows[].Cues.Done.Trail.StepBlocks: use Spacing
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Speed: use SpeedScale
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].left_arm.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].left_arm.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].left_arm.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].right_arm.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].right_arm.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].right_arm.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].left_leg.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].left_leg.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].left_leg.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].right_leg.DepthPx: use Depth
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].right_leg.SlidePx: use Slide
- $.Use.InteractZones[].Rows[].Cues.Done.Clip.Holds[].right_leg.PalmDeg: use Palm
- $.Use.InteractZones[].Rows[].Cues.Done.Jolt[].DegPerS: use RotationRate
- $.Use.InteractZones[].Rows[].Cues.Done.Impulse.Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Done.Throw.Rot: use Rotation
- $.Use.InteractZones[].Rows[].Cues.Done.Throw.RotRandom: use RotationVariation
- $.Use.InteractZones[].Rows[].Cues.Done.Throw.Seconds: use Duration
- $.Use.InteractZones[].Rows[].Cues.Done.Throw.FadeSeconds: use FadeDuration
- $.Use.InteractZones[].Reach.OutSeconds: use OutDuration
- $.Use.InteractZones[].Reach.HoldSeconds: use HoldDuration
- $.Use.InteractZones[].Reach.BackSeconds: use Back
- $.Use.InteractZones[].Reach.TwistSeconds: use TwistDuration
- $.Use.InteractZones[].Reach.ArcPx: use Arc
- $.Use.InteractZones[].Reach.DepthPx: use Depth
- $.Use.InteractZones[].Reach.SlidePx: use Slide
- $.Use.InteractZones[].Reach.TwistDeg: use TwistAngle
- $.Use.InteractZones[].Reach.PushPx: use Push
- $.Use.InteractZones[].Shift.Slots: use "Gate" in the "Gearbox" of the engine, for example "Gate": {"From": "mcs:manual_5"}
- $.Use.InteractZones[].Shift.From: use "Gate" in the "Gearbox" of the engine, for example "Gate": {"From": "mcs:manual_5"}
- $.Use.InteractZones[].Shift.SideDeg: use Side
- $.Use.InteractZones[].Shift.ForeDeg: use Fore
- $.Use.Repair.HpPerItem: use HealthPerItem
- $.Use.Rules.Use[].Item.Kind: use Category
- $.Effects.Cues.Cues[].Include: use Set.From
- $.Effects.Cues.Cues[].Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Effects.Cues.Cues[].Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Effects.Cues.Cues[].Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Effects.Cues.Cues[].Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Effects.Cues.Cues[].Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Effects.Cues.Cues[].Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Effects.Cues.Cues[].Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Effects.Cues.Cues[].Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Effects.Cues.Cues[].Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Effects.Cues.Cues[].Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Effects.Cues.Cues[].Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Effects.Cues.Cues[].Particles[].Distance: use Spacing
- $.Effects.Cues.Cues[].Particles[].IsBright: use Bright
- $.Effects.Cues.Cues[].Particles[].IsBlended: use Blended
- $.Effects.Cues.Cues[].Particles[].Pos: use Position
- $.Effects.Cues.Cues[].Particles[].Rot: use Rotation
- $.Effects.Cues.Cues[].Particles[].RotationRandomness: use RotationVariation
- $.Effects.Cues.Cues[].Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Effects.Cues.Cues[].Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Effects.Cues.Cues[].Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Effects.Cues.Cues[].Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Effects.Cues.Cues[].Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Effects.Cues.Cues[].Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Effects.Cues.Cues[].Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Effects.Cues.Cues[].Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Effects.Cues.Cues[].Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Effects.Cues.Cues[].Particles[].SubParticles: not supported; list the particles in the cue
- $.Effects.Cues.Cues[].Particles[].VelocityVector: use StartVelocity
- $.Effects.Cues.Cues[].Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Effects.Cues.Cues[].Particles[].SpreadFactorVertical: use VelocityVariation
- $.Effects.Cues.Cues[].Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Effects.Cues.Cues[].Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Effects.Cues.Cues[].Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Effects.Cues.Cues[].Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Effects.Cues.Cues[].Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Effects.Cues.Cues[].Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Effects.Cues.Cues[].Sound.SoundId: use Sample
- $.Effects.Cues.Cues[].Sound.Mode: use Mix
- $.Effects.Cues.Cues[].Sound.StartTime: use StartDuration
- $.Effects.Cues.Cues[].Sound.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Effects.Cues.Cues[].Sound.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Effects.Cues.Cues[].Sound.Layers[].SoundId: use Sample
- $.Effects.Cues.Cues[].Sound.Layers[].Rpm: use SpeedBand
- $.Effects.Cues.Cues[].Sound.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Effects.Cues.Cues[].Sound.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Effects.Cues.Cues[].Sound.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Effects.Cues.Cues[].Sound.Pilot.SoundId: use Sample
- $.Effects.Cues.Cues[].Sound.Pilot.StartTime: use StartDuration
- $.Effects.Cues.Cues[].Sound.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Effects.Cues.Cues[].Sound.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Effects.Cues.Cues[].Sound.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Effects.Cues.Cues[].Sound.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Effects.Cues.Cues[].Sound.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Effects.Cues.Cues[].Sound.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Effects.Cues.Cues[].Sound.Pilot.Layers[].SoundId: use Sample
- $.Effects.Cues.Cues[].Sound.Pilot.Layers[].Rpm: use SpeedBand
- $.Effects.Cues.Cues[].Sound.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Effects.Cues.Cues[].Sound.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Effects.Cues.Cues[].Sound.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Effects.Cues.Cues[].Sound.Heat.GainDb: use Gain
- $.Effects.Cues.Cues[].Sound.Heat.BrightDb: use Brightness
- $.Effects.Cues.Cues[].Sound.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Effects.Cues.Cues[].Sound.Heat.Level.From: use Start
- $.Effects.Cues.Cues[].Sound.Heat.Level.To: use End
- $.Effects.Cues.Cues[].Shake[].Pitch: use Movement.Pitch
- $.Effects.Cues.Cues[].Shake[].Yaw: use Movement.Yaw
- $.Effects.Cues.Cues[].Shake[].Roll: use Movement.Roll
- $.Effects.Cues.Cues[].Shake[].Frequency: use Movement.Frequency
- $.Effects.Cues.Cues[].Shake[].Hold: use Movement.Hold
- $.Effects.Cues.Cues[].Shake[].Decay: use Movement.Decay
- $.Effects.Cues.Cues[].Shake[].Damping: use Movement.Damping
- $.Effects.Cues.Cues[].Shake[].Random: use Movement.Random
- $.Effects.Cues.Cues[].Shake[].Inside: use Falloff.Inside
- $.Effects.Cues.Cues[].Shake[].Loudness: use Falloff.Loudness
- $.Effects.Cues.Cues[].Shake[].Radius: use Falloff.Radius
- $.Effects.Cues.Cues[].Shake[].Reach: use Falloff.Reach
- $.Effects.Cues.Cues[].Glare.Recover: delete this key. A shot makes the picture dark for one frame
- $.Effects.Cues.Cues[].Glare.Frames: delete this key. A shot makes the picture dark for one frame
- $.Effects.Cues.Cues[].Light.Laser.Mrad: use Divergence, degrees (Mrad x 0.0573)
- $.Effects.Cues.Cues[].Light.Laser.MinPx: use MinSize
- $.Effects.Cues.Cues[].Light.Laser.DotPx: use DotSize
- $.Effects.Cues.Cues[].Light.Laser.GlareDeg: use Glare
- $.Effects.Cues.Cues[].Light.Laser.Dot.CorePx: use CoreSize
- $.Effects.Cues.Cues[].Light.Laser.Dot.GlowPx: use GlowSize
- $.Effects.Cues.Cues[].Light.Laser.Dot.RingPx: use RingSize
- $.Effects.Cues.Cues[].Emissive.Spread.From: use Origin
- $.Effects.Cues.Cues[].Gain.From: use Start
- $.Effects.Cues.Cues[].Gain.To: use End
- $.Effects.Cues.Cues[].Heat.TemperatureC: use Temperature
- $.Effects.Cues.Cues[].Trail.LifeSeconds: use Lifetime
- $.Effects.Cues.Cues[].Trail.WidthPx: use Width
- $.Effects.Cues.Cues[].Trail.FadeInBlocks: use FadeInDistance
- $.Effects.Cues.Cues[].Trail.StepBlocks: use Spacing
- $.Effects.Cues.Cues[].Clip.Speed: use SpeedScale
- $.Effects.Cues.Cues[].Clip.Holds[].Seconds: use Duration
- $.Effects.Cues.Cues[].Clip.Holds[].left_arm.DepthPx: use Depth
- $.Effects.Cues.Cues[].Clip.Holds[].left_arm.SlidePx: use Slide
- $.Effects.Cues.Cues[].Clip.Holds[].left_arm.PalmDeg: use Palm
- $.Effects.Cues.Cues[].Clip.Holds[].right_arm.DepthPx: use Depth
- $.Effects.Cues.Cues[].Clip.Holds[].right_arm.SlidePx: use Slide
- $.Effects.Cues.Cues[].Clip.Holds[].right_arm.PalmDeg: use Palm
- $.Effects.Cues.Cues[].Clip.Holds[].left_leg.DepthPx: use Depth
- $.Effects.Cues.Cues[].Clip.Holds[].left_leg.SlidePx: use Slide
- $.Effects.Cues.Cues[].Clip.Holds[].left_leg.PalmDeg: use Palm
- $.Effects.Cues.Cues[].Clip.Holds[].right_leg.DepthPx: use Depth
- $.Effects.Cues.Cues[].Clip.Holds[].right_leg.SlidePx: use Slide
- $.Effects.Cues.Cues[].Clip.Holds[].right_leg.PalmDeg: use Palm
- $.Effects.Cues.Cues[].Jolt[].DegPerS: use RotationRate
- $.Effects.Cues.Cues[].Impulse.Seconds: use Duration
- $.Effects.Cues.Cues[].Throw.Rot: use Rotation
- $.Effects.Cues.Cues[].Throw.RotRandom: use RotationVariation
- $.Effects.Cues.Cues[].Throw.Seconds: use Duration
- $.Effects.Cues.Cues[].Throw.FadeSeconds: use FadeDuration
- $.Effects.Variables{}.Type: use ValueKind
