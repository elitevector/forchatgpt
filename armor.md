# armor

## $: armor

An armour item, a vest or a plate.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| General | block General | NONE | required | The name and the texts of the armour, and its item. |
| Type | item type: vest or plate | NONE | absent | The type of the item: vest or plate. It applies only with General.Stack. |
| Body | block armor body | NONE | {} | The mass and the material of the item in the world. |
| Model | block armor model | NONE | required | The model of the armour and its parts that move. |
| Wear | block armor wear | NONE | {} | The equipment slot, the rounds, the modules and the headset. |
| Protection | block armor protection | NONE | {} | What the armour stops, and how a player puts plates in it. |
| Effects | block armor effects | NONE | {} | The sounds and the particles of the armour. |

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

## $.Body: armor body

The mass and the material of the item in the world.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Mass | number 0..100 | KG | 1.0 | The mass of the item. |
| Material | penetration material | NONE | absent | The material that a round meets when it hits the item in the world. If it is absent, there is none. |
| Collision | block armor body collision | NONE | {} | The collision shape of the item in the world. |

## $.Body.Collision: armor body collision

The collision shape of the item in the world.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Model | string | NONE | absent | The collision model of the item. If it is absent, it is one box around the model. |

## $.Model: armor model

The model of the armour on a player, its texture and its parts that move.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| File | string | NONE | required | The model of the armour. |
| Texture | string | NONE | required | The texture of the model. |
| MountBone | model bone | NONE | "payload_mount" | The bone that holds the round. |
| Cull | boolean | NONE | false | If true, the inner sides of the model are not drawn. Use it for a thin model. |
| Bones | list of block bone row | NONE | [] | The bones that move with the player. |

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

## $.Wear: armor wear

How a player wears the armour, and what it holds.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Slot | string | NONE | "chest" | The equipment slot: head, chest, legs or feet. All other words are chest. |
| CookOffOnLethal | boolean | NONE | true | If true, the round on the armour explodes when a craft or an explosion makes a hit that kills the player. |
| Preloaded | projectile id | NONE | "" | The id of the round that is on the armour at the start. If it is empty, it is the first of Projectiles. |
| Projectiles | list of block round row | NONE | [] | The rounds that the armour can hold, and their positions. |
| Parts | list of module slots | NONE | [] | The slots for modules on the armour. |
| Hearing | block hearing | NONE | absent | The headset on the armour. It is an option of a slot in Parts. |

## $.Wear.Projectiles[]: round row

A round that the armour can hold, and its place.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | projectile id or a block with From | NONE | required | The id of the round. An object with From changes the round on this armour. |
| Name | string | NONE | required | The name of the item, or a language key. |
| Attach | block Attach | NONE | absent | The place on the carrier. |

## $.Wear.Projectiles[].Attach: Attach

A place relative to a bone of the model.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone. |
| Offset | offset vector | PIXELS | [0.0,0.0,0.0] | Moves the thing from the bone. |
| Rotation | rotation vector | DEGREES | [0.0,0.0,0.0] | Turns the thing around the X, Y and Z axes. |
| Scale | number 0.01..100.0 | NONE | 1.0 | The scale. |

## $.Wear.Parts[]: part slot

A slot that holds one fitted part.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the slot. |
| Label | text string or language map | NONE | absent | The name that the player sees. |
| At | model bone or a list of them | NONE | [] | The bones where the fitted part sits. The bones after the first show spare copies. |
| Default | string | NONE | "" | The id of the option at the start. An empty string leaves the slot empty. |
| Options | list of block part option or a "From" preset | NONE | [] | The parts that fit the slot. |
| Spare | block spare | NONE | absent | The looks of the spare copy, for example the next magazine. |
| Key | key name or block Key | NONE | absent | The key that fits the next option. If it is absent, the player changes the part only in the menu. |
| Accepts | list of string | NONE | [] | The slot also takes each option whose General.Fits is one of these tags. |
| Rail | block rail | NONE | absent | The line on which the fitted part slides. If the key is absent, the part does not slide. |
| Holds | map of limb holds | NONE | absent | What each limb holds while the menu shows this slot. If the key is absent, the menu decides. |
| Duration | number 0.0..60.0 | SECONDS | 0.0 | The time in which a worn part moves from one option to the next. 0 moves it immediately. |

## $.Wear.Parts[].Options[]: part option

One part that can sit in the slot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the option. |
| General | block option general | NONE | {} | The name, the item and the mass. |
| Model | block option model | NONE | {} | What the option draws on the gun. |
| Use | block option use | NONE | {} | What the option changes on the gun. |
| Rest | block rest | NONE | absent | Replaces the Rest block of the gun while the option is fitted. |
| Sets | map of string | NONE | {} | When the player fits this option, these slots change too. The map gives the slot id and the option id. |
| SetsOff | map of string | NONE | {} | When the player removes this option, these slots change too. The map gives the slot id and the option id. |
| Unload | block unload | NONE | absent | The magazine that the gun reloads while the option is fitted, also when it is full. |
| Eyepiece | block eyepiece | NONE | absent | The eyepiece of a worn device. Only the parts of worn items use it. |
| Screen | block Screen | NONE | absent | The screen of the option. |
| Motion | map of Type: pose, hold, clip, lean | NONE | absent | The Motion entries that replace the entries of the gun while the option is fitted. |

## $.Wear.Parts[].Options[].General: option general

The name, the item and the mass of the option.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Label | text string or language map | NONE | absent | The name that the player sees. |
| Short | text string or language map | NONE | absent | The short name on a card. If the key is absent, the card shows Label. |
| Item | string | NONE | "" | The item that the player must have to fit the option. If the key is absent, the option is always available. |
| Icon | block Icon | NONE | absent | How the inventory draws the item. |
| Fits | string | NONE | "" | The tag for the Accepts lists of other slots. |
| Tags | list of string | NONE | [] | Words for conditions. While the option is fitted, the variable part.<slot>.<tag> is true. |
| Mass | number 0..100 | KG | 0.0 | The mass that the option adds to the gun. |

## $.Wear.Parts[].Options[].General.Icon: Icon

A 3D model as the icon of the item in the inventory.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Size | number 0.0..1.0 | NONE | 1.0 | The share of the slot that the longer side of the picture fills. It must be above 0. |
| Turn | vector [x,y,z] | DEGREES | [0.0,0.0,0.0] | The rotation of the model around its centre: x, y, z. |
| Model | string | NONE | "" | The model of the icon. If it is empty, the model of the item applies. |
| Texture | string | NONE | "" | The texture of the icon. If it is empty, the texture of the model applies. |
| Bones | list of string | NONE | [] | The bones that the icon shows, together with all bones below them. If it is empty, the icon shows all bones. |

## $.Wear.Parts[].Options[].Model: option model

What the option draws on the gun.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| File | string | NONE | "" | The model file of the option. If the key is absent, the bone is in the model of the gun. |
| Texture | string | NONE | "" | The texture of that model. If the key is absent, the texture of the gun is used. |
| Collision | string | NONE | "" | The collision model that the option adds to the gun. |
| Bone | model bone | NONE | "" | The root bone of the option. The bone and all bones below it show while the option is fitted. |
| Bones | list of block bone row | NONE | [] | The movements of the bones of the option. |
| HideBones | list of model bone | NONE | [] | The bones of the gun that the option hides. |
| ShowBones | list of model bone | NONE | [] | The bones of the gun that show only while the option is fitted. |
| Offset | point [x, y, z] px | PIXELS | [-0.0,0.0,0.0] | Moves the option from its place in the slot. |

## $.Wear.Parts[].Options[].Model.Bones[]: bone row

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

## $.Wear.Parts[].Options[].Model.Bones[].Drive[]: drive term

One value that moves the part.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Channel | variable name or impulse:<name> | NONE | required | The variable or the cue impulse to read. |
| Gain | number -1000.0..1000.0 | NONE | 1.0 | Multiplies the value. |

## $.Wear.Parts[].Options[].Model.Bones[].Joint: joint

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

## $.Wear.Parts[].Options[].Model.Bones[].Joint.Latch: latch

Holds a joint at one angle until a force breaks it loose.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| At | number | DEGREES | required | The angle that the latch holds. |
| Within | number 0.01..90 | DEGREES | 2.0 | The latch closes and holds within this distance from its angle. |
| HoldTorque | number 0..1000000000 | NEWTON_METRES | required | The largest torque of the latch. |
| Stiffness | number 0..1000000000 | NONE | absent | How strongly the latch holds its angle, in newton metres for each radian. If the key is absent, Stiffness of the joint is used. |
| Damping | number 0..1000000000 | NONE | absent | How strongly the latch slows the joint. If the key is absent, Damping of the joint is used. |
| ReleaseForce | number 1..1000000000 | NEWTONS | absent | A shock with this force opens the latch. If the key is absent, a shock does not open it. |

## $.Wear.Parts[].Options[].Model.Bones[].Joint.Raise: raise

Changes the lower limit of the joint with the angle of a different bone. For example, a gun goes above the hull.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone whose angle sets the limit. It must have a revolute joint. |
| Zones | list of block raise zone | NONE | required | The ranges, in the order of Start. |

## $.Wear.Parts[].Options[].Model.Bones[].Joint.Raise.Zones[]: raise zone

A range of angles of the other bone, with the lower limit of this joint in it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Start | number 0..180 | DEGREES | required | The angle where the range starts. |
| End | number 0..180 | DEGREES | required | The angle where the range ends. |
| MinAngle | number -36000..36000 | DEGREES | required | The lower limit of this joint in the range. |

## $.Wear.Parts[].Options[].Model.Bones[].Follow: follow

The bone takes its angle from a different bone.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone to follow. |
| Ratio | number | NONE | 1.0 | Multiplies the angle of that bone. |
| AngleOffset | number | DEGREES | 0.0 | Adds this angle after Ratio. |
| MinAngle | number -36000..36000 | DEGREES | -180.0 | The lowest angle of the result. |
| MaxAngle | number -36000..36000 | DEGREES | 180.0 | The highest angle of the result. |
| Plus | list of block follow term | NONE | [] | More bones whose angles are added. |

## $.Wear.Parts[].Options[].Model.Bones[].Follow.Plus[]: follow term

One more bone whose angle is added.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone to follow. |
| Ratio | number | NONE | 1.0 | Multiplies the angle of that bone. |

## $.Wear.Parts[].Options[].Model.Bones[].Swing: swing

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

## $.Wear.Parts[].Options[].Model.Bones[].Detach: detach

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

## $.Wear.Parts[].Options[].Model.Bones[].Detach.Bend: bend

How an explosion bends a wheel that stays on the craft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Impulse | number 1..1000000000 | NONE | required | An explosion that gives the wheel more than this impulse bends it, in newton-seconds. It must be less than the BlastImpulse of the wheel. |
| MaxAngle | number 1..60 | DEGREES | required | The largest angle of the bent wheel. The bend grows with the impulse up to this angle. |

## $.Wear.Parts[].Options[].Model.Bones[].Fade: fade

How a loose part or a dropped item fades out and goes away.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Delay | number 0..3600 | SECONDS | required | The time from the first contact with the ground to the start of the fade. |
| Duration | number 0..600 | SECONDS | 10.0 | How long the fade takes. |

## $.Wear.Parts[].Options[].Use: option use

What the option changes on the gun.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Aim | block aim | NONE | absent | The keys here replace the same keys of the Aim block of the gun. |
| FireControl | string | NONE | "" | The mount that the gun fires while the option is fitted. It must have a FireControl entry. |
| FirePosition | model bone | NONE | "" | The bone where the shot starts while the option is fitted. |
| Handling | block handling | NONE | {} | How the option changes the kick, the sway, the spread and the shot. |
| Parts | list of block part slot | NONE | [] | The slots on the option itself. They exist only while the option is fitted. |
| Wall | block wall | NONE | absent | The keys here replace the same keys of the Wall block of the gun. |

## $.Wear.Parts[].Options[].Use.Aim: aim

How the player aims and what the sight shows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | "" | The bone of the sight. The aim puts it on the line of view. |
| Distance | number 0.0..16.0 | BLOCKS | 0.25 | The distance from the eye to the sight. |
| Duration | number 0.0..10.0 | SECONDS | 0.2 | The time to raise the gun to the aim. |
| Zoom | zoom stop or ascending list | NONE | 1.0 | The magnification of the sight. A list gives the stops for the mouse wheel. |
| ZoomStep | number 0.01..10.0 | NONE | 0.25 | The change of the magnification for one step of the mouse wheel. |
| Lens | block lens or a "From" preset | NONE | absent | The glass of a sight that magnifies. |
| Blur | block blur | NONE | {} | The blur of the screen around the sight. |
| Ranges | ascending list of ranges | BLOCKS | absent | The ranges for which the player can set the sight. |
| RangeKey | string | NONE | "key.keyboard.x" | The player holds this key and turns the mouse wheel to change the range. |
| ZoomKey | string | NONE | "" | The key that goes to the next zoom stop. If you set it, the mouse wheel does not zoom. |
| Switch | block Switch | NONE | {} | The dark moment and the sound when the zoom stop changes. |
| Sensors | block Sensors | NONE | {"Availability":"off"} | The sensor that the lens shows instead of the day picture. |
| Canted | boolean | NONE | false | This sight is a side sight. The player aims with it only while the gun is tilted. |
| ZoomStart | number 1.0..64.0 | NONE | absent | The zoom stop at the start. If the key is absent, the highest stop is used. |
| WheelStops | boolean | NONE | false | The mouse wheel goes from one zoom stop to the next. |
| OutDuration | number 0.0..10.0 | SECONDS | absent | The time to lower the gun from the aim. If the key is absent, Duration is used. |
| Ease | ease | NONE | absent | How the speed of the aim movement changes. If the key is absent, the speed is constant. |

## $.Wear.Parts[].Options[].Use.Aim.Lens: lens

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

## $.Wear.Parts[].Options[].Use.Aim.Lens.Dot: dot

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

## $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Ring: ring

A ring around the dot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number | DEGREES | required | The diameter of the ring. |
| Width | number | DEGREES | 0.020000000794728596 | The width of the line of the ring. |
| Marks | 0 or 4 | NONE | 0 | The number of tick marks. The marks are at 12, 3, 6 and 9 o'clock. |
| TickAngle | number | DEGREES | 0.17333332697550455 | The length of a tick mark. |
| TickWidth | number | DEGREES | 0.022000000874201456 | The width of a tick mark. |
| GapAngle | number | DEGREES | 0.0 | The gap that the ring leaves around each tick mark. 0 makes no gap. |

## $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks: marks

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

## $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Fit: fit

How the marks fit the field stop.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Zoom | number 1.0..64.0 | NONE | required | The zoom at which the field stop has the radius of Units. |
| Units | number 0.001..10000.0 | NONE | required | The radius of the field stop at this zoom, in the units of the marks. |

## $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Rows[]: mark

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

## $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Rows[].Repeat[]: repeat step

A series of copies of a mark.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Count | integer 1..20000 | NONE | required | The number of marks in the series. The first mark is the original. |
| Step | list of 2 numbers -1000.0..1000.0 | NONE | required | The [x, y] distance from one mark to the next, in the units of the marks. |

## $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Rangefinder: rangefinder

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

## $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Rangefinder.Rows[]: mark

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

## $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Rangefinder.Rows[].Repeat[]: repeat step

A series of copies of a mark.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Count | integer 1..20000 | NONE | required | The number of marks in the series. The first mark is the original. |
| Step | list of 2 numbers -1000.0..1000.0 | NONE | required | The [x, y] distance from one mark to the next, in the units of the marks. |

## $.Wear.Parts[].Options[].Use.Aim.Blur: blur

A blur of the screen around the sight.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Strength | number 0.0..256.0 | PIXELS | 0.0 | The strength of the blur at Full, on a picture 1080 pixels high. |
| Sharp | number 0.0..2.0 | NONE | 0.12 | The radius of the sharp area around the sight, as a share of the picture height. |
| Full | number 0.0..4.0 | NONE | 0.45 | The distance from the sight at which the blur is full, as a share of the picture height. |
| Focus | block focus | NONE | {"Focal":1.0,"ApertureRatio":1.0,"Field":1.0,"MaxSize":0.0} | The blur by distance. |

## $.Wear.Parts[].Options[].Use.Aim.Blur.Focus: focus

A blur that grows with the distance from the focus.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Distance | number 0.0..4096.0 | BLOCKS | 0.0 | The distance at which the picture is sharp. 0 is infinity. |
| Focal | number 1.0..500.0 | MILLIMETRES | required | The focal length of the lens. |
| ApertureRatio | number 0.5..32.0 | NONE | required | The focal length divided by the diameter of the aperture. |
| Field | number 1.0..100.0 | MILLIMETRES | required | The part of the image plane that fills the height of the picture. |
| MaxSize | number 0.0..256.0 | PIXELS | required | The diameter of the largest blur circle, on a picture 1080 pixels high. 0 makes no blur. |
| SharpSize | number 0.0..256.0 | PIXELS | 0.0 | A blur circle of this diameter stays sharp, on a picture 1080 pixels high. |

## $.Wear.Parts[].Options[].Use.Aim.Switch: picture switch

The short dark moment when the picture changes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Out | number 0..2 | SECONDS | 0.04 | The time in which the picture becomes dark. |
| Black | number 0..2 | SECONDS | 0.04 | How long the picture stays dark. |
| In | number 0..2 | SECONDS | 0.1 | The time in which the new picture appears. |
| Depth | number 0..1 | NONE | 0.6 | How dark the picture becomes. 1 is black. |
| Sound | string | NONE | "" | The sound when the picture changes. |
| ThermalSound | string | NONE | "" | The sound when the picture changes to thermal. |

## $.Wear.Parts[].Options[].Use.Aim.Sensors: camera sensors

The sensors of a camera or a sight, for example thermal.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Availability | sensor availability: off, toggle or only | NONE | required | "off" has no sensor, "toggle" lets the player switch it, "only" always shows it. |
| Ids | list of sensor preset ids | NONE | ["mcs:thermal"] | The ids of the sensor presets. |
| Zoom | list of zoom stops | NONE | absent | The zoom stops while a sensor is on. If the key is absent, the stops of the camera are used. |
| AimZoom | number 1.0..16.0 | NONE | absent | The magnification while the player holds the use button and a sensor is on. |

## $.Wear.Parts[].Options[].Use.Handling: handling

How a fitted part changes the gun. The values of all fitted parts multiply.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| KickScale | number 0.1..10.0 | NONE | 1.0 | Multiplies the kick. |
| SwayScale | number 0.1..10.0 | NONE | 1.0 | Multiplies the sway. |
| Spread | number 0.1..10.0 | NONE | 1.0 | Multiplies the spread of the shots. |
| Velocity | number 0.1..10.0 | NONE | 1.0 | Multiplies the speed of the round. |
| Stealth | number 0.0..1.0 | SHARE | 0.0 | The part of the distance at which mobs hear the shot that is removed. |

## $.Wear.Parts[].Options[].Use.Parts[]: part slot

see $.Wear.Parts[]

## $.Wear.Parts[].Options[].Use.Wall: wall

How the gun pulls back from a wall. The pose is the "wall" entry of Motion.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Movement | block wall movement | NONE | {} | When the wall pose starts. |
| Close | number 0.0..16.0 | BLOCKS | 0.3 | The gun is fully in the wall pose at this distance. If it is not less than Movement.Reach, the wall pose is off. |
| Timing | block wall timing | NONE | {} | How long the movement takes. |
| Hitbox | block wall hitbox | NONE | absent | The gun touches the blocks as a body. If the key is absent, only the distance to the block counts. |

## $.Wear.Parts[].Options[].Use.Wall.Movement: wall movement

When the wall pose starts.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Reach | number 0.0..16.0 | BLOCKS | 0.0 | The gun starts to pull back when a block is nearer to the eye than this. |

## $.Wear.Parts[].Options[].Use.Wall.Timing: wall timing

How long the movement takes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Duration | number 0.0..10.0 | SECONDS | 0.15 | The time to pull the gun back. |

## $.Wear.Parts[].Options[].Use.Wall.Hitbox: wall hitbox

How the gun touches the blocks as a body.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| PullShare | number 0.0..4.0 | NONE | 0.44 | How far the gun must move back to be fully in the wall pose, as a part of its length. |
| OutDuration | number 0.0..10.0 | SECONDS | 0.45 | The time in which the gun goes back to its usual pose. |
| Force | number 1.0..5000.0 | NEWTONS | 150.0 | The largest force with which the hands move the gun. |
| Torque | number 0.1..2000.0 | NEWTON_METRES | 60.0 | The largest torque with which the hands turn the gun. |
| Friction | number 0.0..2.0 | NONE | 0.3 | The friction between the gun and the blocks. |
| PressForce | number 0.0..5000.0 | NEWTONS | 30.0 | The largest force with which the gun pushes into a block. |
| BumpSpeed | number 0.0..100.0 | BLOCKS_PER_SECOND | 1.5 | A contact that is faster than this starts the cue event "bump". 0 turns the event off. |
| Support | block wall support | NONE | {} | How a block steadies the gun that lies on it. |

## $.Wear.Parts[].Options[].Use.Wall.Hitbox.Support: wall support

How a wall or an edge steadies the gun.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| KickScale | number 0.0..1.0 | NONE | 0.6 | Multiplies the kick while a block carries the gun. |
| SwayScale | number 0.0..1.0 | NONE | 0.5 | Multiplies the sway while a block carries the gun. |
| Duration | number 0.0..10.0 | SECONDS | 0.25 | The time in which the gun becomes steady. |

## $.Wear.Parts[].Options[].Rest: rest

How the gun rests on a bipod or a surface. The pose is the "rest" entry of Motion.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Feet | list of model bone | NONE | [] | The bones that stand on the surface. If the list is empty, the gun cannot rest. |
| When | condition | NONE | {} | The condition for the rest. An empty condition lets the gun rest at all times. |
| Hold | list of model bone | NONE | [] | The bones that clips do not move while the gun rests. |
| Movement | block rest movement | NONE | {} | Where the gun can rest and how steady it is. |
| Timing | block rest timing | NONE | {} | How long the movement takes. |

## $.Wear.Parts[].Options[].Rest.Movement: rest movement

Where the gun can rest and how steady it is.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Reach | number 0.01..4.0 | BLOCKS | 0.4 | How far above or below each foot a surface can be. |
| Distance | number 0.0..16.0 | BLOCKS | 0.3 | The rest ends when the player moves farther than this. |
| KickScale | number 0.0..10.0 | NONE | 1.0 | Multiplies the kick while the gun rests. |
| SwayScale | number 0.0..10.0 | NONE | 1.0 | Multiplies the sway while the gun rests. |
| Spread | number 0.0..10.0 | NONE | 1.0 | Multiplies the spread of the shots while the gun rests. |
| Yaw | number 0.0..180.0 | DEGREES | 180.0 | How far the player can turn the gun to each side. |
| PitchUp | number 0.0..180.0 | DEGREES | 180.0 | How far the player can raise the gun. |
| PitchDown | number 0.0..180.0 | DEGREES | 180.0 | How far the player can lower the gun. |

## $.Wear.Parts[].Options[].Rest.Timing: rest timing

How long the movement takes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Duration | number 0.0..10.0 | SECONDS | 0.35 | The time to put the gun on its feet. |
| Quick | number 0.0..5.0 | SECONDS | 0.0 | The Hold bones stay still in a clip, but a movement that is shorter than this still moves them. 0 stops all movements. |

## $.Wear.Parts[].Options[].Unload: unload

The mount that reloads while the option is fitted.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Mount | mount id | NONE | required | The id of the mount. The mount must have a magazine. |
| Reload | block Reload | NONE | required | How the mount reloads. |

## $.Wear.Parts[].Options[].Unload.Reload: Reload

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

## $.Wear.Parts[].Options[].Unload.Reload.Variants[]: Reload variant

A different reload that can replace the usual one.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the reload. |
| Duration | number 0.05..600 | SECONDS | required | The time of the reload. |
| Weight | number 0..1000 | NONE | 1.0 | How frequently this reload occurs, relative to the others. |
| Twice | boolean | NONE | true | If true, this reload can occur two times in sequence. |
| When | condition | NONE | absent | The reload always occurs while this condition is true, and never by chance. |

## $.Wear.Parts[].Options[].Eyepiece: eyepiece

A sight that the player wears, for night vision or thermal vision.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Sensor | string | NONE | required | The sensor preset that makes the picture. |
| Lens | block lens or a "From" preset | NONE | required | The lens of the sight. It must have Ocular or Oculars. |
| Power | block power | NONE | {} | The battery that the sight uses. |
| FirstPerson | block eyepiece first person | NONE | {} | The position of the sight in first person. |
| Glow | block eyepiece glow | NONE | {} | The bones that give light while the sight is on. |
| Blur | block blur | NONE | {} | The blur around the picture while the sight is on. |
| View | block tubes view | NONE | absent | The circles that the player sees while the sight is down. If it is absent, the player sees the device. |

## $.Wear.Parts[].Options[].Eyepiece.Lens: lens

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

## $.Wear.Parts[].Options[].Eyepiece.Lens.Dot: dot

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

## $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Ring: ring

A ring around the dot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number | DEGREES | required | The diameter of the ring. |
| Width | number | DEGREES | 0.020000000794728596 | The width of the line of the ring. |
| Marks | 0 or 4 | NONE | 0 | The number of tick marks. The marks are at 12, 3, 6 and 9 o'clock. |
| TickAngle | number | DEGREES | 0.17333332697550455 | The length of a tick mark. |
| TickWidth | number | DEGREES | 0.022000000874201456 | The width of a tick mark. |
| GapAngle | number | DEGREES | 0.0 | The gap that the ring leaves around each tick mark. 0 makes no gap. |

## $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks: marks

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

## $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Fit: fit

How the marks fit the field stop.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Zoom | number 1.0..64.0 | NONE | required | The zoom at which the field stop has the radius of Units. |
| Units | number 0.001..10000.0 | NONE | required | The radius of the field stop at this zoom, in the units of the marks. |

## $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Rows[]: mark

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

## $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Rows[].Repeat[]: repeat step

A series of copies of a mark.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Count | integer 1..20000 | NONE | required | The number of marks in the series. The first mark is the original. |
| Step | list of 2 numbers -1000.0..1000.0 | NONE | required | The [x, y] distance from one mark to the next, in the units of the marks. |

## $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Rangefinder: rangefinder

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

## $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Rangefinder.Rows[]: mark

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

## $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Rangefinder.Rows[].Repeat[]: repeat step

A series of copies of a mark.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Count | integer 1..20000 | NONE | required | The number of marks in the series. The first mark is the original. |
| Step | list of 2 numbers -1000.0..1000.0 | NONE | required | The [x, y] distance from one mark to the next, in the units of the marks. |

## $.Wear.Parts[].Options[].Eyepiece.Power: power

The battery that a worn sight uses.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Slot | string | NONE | "" | The worn slot that holds the battery. If it is empty, the sight needs no battery. |
| Draw | number 0.0..1000.0 | NONE | 0.6 | The power that the sight uses, in watts. |
| LowShare | number 0.0..1.0 | SHARE | 0.15 | The charge below which the battery is shown as low. |

## $.Wear.Parts[].Options[].Eyepiece.FirstPerson: eyepiece first person

The position of the sight in first person.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Offset | vector [x,y,z] | BLOCKS | [0.0,0.0,0.0] | The position of the middle of the oculars from the eye: x right, y up, -z forward. |
| Scale | number 0.01..10.0 | NONE | 1.0 | The scale of the model. |
| EyeSpacingShare | number 0.0..2.0 | NONE | 1.0 | The share of the distance between the two inner oculars that stays. |

## $.Wear.Parts[].Options[].Eyepiece.Glow: eyepiece glow

The bones that give light while the sight is on.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bones | list of model bone | NONE | [] | The model bones that give light. |
| Color | colour "#RRGGBB" | NONE | "#FFFFFF" | The colour of the light. |

## $.Wear.Parts[].Options[].Eyepiece.Blur: blur

A blur of the screen around the sight.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Strength | number 0.0..256.0 | PIXELS | 0.0 | The strength of the blur at Full, on a picture 1080 pixels high. |
| Sharp | number 0.0..2.0 | NONE | 0.12 | The radius of the sharp area around the sight, as a share of the picture height. |
| Full | number 0.0..4.0 | NONE | 0.45 | The distance from the sight at which the blur is full, as a share of the picture height. |
| Focus | block focus | NONE | {"Focal":1.0,"ApertureRatio":1.0,"Field":1.0,"MaxSize":0.0} | The blur by distance. |

## $.Wear.Parts[].Options[].Eyepiece.Blur.Focus: focus

A blur that grows with the distance from the focus.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Distance | number 0.0..4096.0 | BLOCKS | 0.0 | The distance at which the picture is sharp. 0 is infinity. |
| Focal | number 1.0..500.0 | MILLIMETRES | required | The focal length of the lens. |
| ApertureRatio | number 0.5..32.0 | NONE | required | The focal length divided by the diameter of the aperture. |
| Field | number 1.0..100.0 | MILLIMETRES | required | The part of the image plane that fills the height of the picture. |
| MaxSize | number 0.0..256.0 | PIXELS | required | The diameter of the largest blur circle, on a picture 1080 pixels high. 0 makes no blur. |
| SharpSize | number 0.0..256.0 | PIXELS | 0.0 | A blur circle of this diameter stays sharp, on a picture 1080 pixels high. |

## $.Wear.Parts[].Options[].Eyepiece.View: tubes view

The circles that the player sees while the device is down.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Tubes | list of block tube | NONE | required | The circles of the view, 4 or less. |
| Vignette | number 0.0..1.0 | SHARE | 0.3 | The darkness at the rim of a circle. 1 is black. |
| VignetteFrom | number 0.0..0.99 | SHARE | 0.6 | The share of the radius at which the dark rim starts. |
| Edge | number 0.0..512.0 | PIXELS | 2.0 | The width of the soft rim of a circle, on a screen 1080 pixels high. |
| Distortion | number 0.0..0.5 | NONE | 0.0 | The barrel distortion at the rim. |
| Aberration | number 0.0..5.0 | PERCENT | 0.0 | The colour fringe at the rim. |
| Dark | number 0.0..2.0 | SECONDS | 0.25 | How long the screen is black between the device and the circles. |
| AutoGain | block auto gain | NONE | {} | The brightness control of each circle. |
| Sway | number 0.0..4.0 | NONE | 1.0 | The share of the turn of the device that the circles follow. |
| PlainGain | number 1.0..40.0 | NONE | 6.0 | The brightness factor of the unlit world while the device moves. |
| DarkFrom | number 0.0..1.0 | SHARE | 1.0 | The share of the movement down after which the screen becomes black. |

## $.Wear.Parts[].Options[].Eyepiece.View.Tubes[]: tube

One circle of the view.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| X | number -4.0..4.0 | NONE | 0.0 | The distance of the centre to the right of the screen centre, in screen heights. |
| Y | number -2.0..2.0 | NONE | 0.0 | The distance of the centre above the screen centre, in screen heights. |
| Radius | number 0.01..2.0 | NONE | required | The radius of the circle, in screen heights. |

## $.Wear.Parts[].Options[].Eyepiece.View.AutoGain: auto gain

The brightness control of each tube. It is on when Max is more than Min. If it is off, one control sets the full picture.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Target | number 0.01..0.99 | NONE | 0.3 | The mean brightness that the control sets. |
| Duration | number 0.01..30.0 | SECONDS | 0.6 | The time in which the brightness settles. |
| Min | number 0.05..20.0 | NONE | 1.0 | The control is on when Max is more than Min. The sensor sets the limits of the gain. |
| Max | number 0.05..20.0 | NONE | 1.0 | The control is on when Max is more than Min. The sensor sets the limits of the gain. |

## $.Wear.Parts[].Options[].Screen: screen

A live screen on a face of a model: a camera picture or a page.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The model bone that has the face of the screen. |
| Source | source: camera, page | NONE | "camera" | The type of the screen: camera shows the view from a bone, page shows a drawn page. |
| Camera | model bone | NONE | absent | For a camera: the bone from which the camera looks, along its -Z axis. |
| FieldOfView | number 1.0..120.0 | DEGREES | absent | For a camera: the field of view across the long side of the face. If it is absent, it is 20 degrees. |
| Frequency | integer 0..240 | PER_SECOND | absent | The number of pictures each second. 0 draws each frame. If it is absent, a camera has 30 and a page has 10. |
| ViewDistance | number 0.0..4096.0 | BLOCKS | absent | For a camera: the view distance. 0 uses the view distance of the main picture, also if the key is absent. |
| Sensors | block camera sensors | NONE | absent | For a camera: the sensor of the picture. The screen has one sensor or none, and no zoom. |
| Lens | block Lens | NONE | {} | The glass of the screen. |
| Face | face: down, up, north, south, west, east | NONE | absent | The side of the first cube of the bone that is the screen. A mesh bone has only one face. |
| Seats | list of seat id | NONE | [] | The seats from which the screen is visible on a craft. If it is empty, all seats see it. |
| Live | live: always, aimed | NONE | "always" | For a camera on a held item: always shows the picture while the item is held, aimed only while the player aims. |
| Resolution | list of integer 4..2048 | PIXELS | absent | For a page: the size of the picture, [width, height]. If it is absent, it is 192 x 160. |
| Pages | list of string | NONE | [] | For a page: the ids of the pages. An id is a document in pages. The first page is the start page. |
| Page | string | NONE | "" | For a page: the mechanism that holds the selected page. Its states are the ids of the pages without their pack. If the key is empty, the mechanism is <bone>_page, and the keys of the screen make it. |
| Power | string | NONE | "" | For a page: the mechanism that holds the power state, off or on. If the key is empty, the mechanism is <bone>_power, and the power key makes it. |
| Brightness | string | NONE | "" | For a page: the mechanism that holds the brightness state. If the key is empty, the mechanism is <bone>_brightness, and the keys of the screen make it. |
| Range | string | NONE | "" | For a page: the mechanism that holds the range of the map. If the key is empty, the mechanism is <bone>_range, and the keys of the screen make it. |
| Levels | map of number | NONE | {"bright":1.0,"dim":0.43,"normal":0.76} | For a page: the brightness of each state. A state that is not in the list uses normal. |
| Ranges | map of number | BLOCKS | {"close":125.0,"far":1000.0,"near":250.0} | For a page: the map range of each state. A state that is not in the list uses medium. |
| Keys | list of block screen key | NONE | [] | For a page: the keys of the screen. |
| Boot | block screen boot | NONE | absent | For a page: the picture that shows while the screen starts. |
| Bezel | block screen bezel | NONE | absent | For a page: the frame around the picture. |
| Options | map of number | NONE | {} | For a page: TextSize is the height of the captions (8). Glow is the strength of the glow of the picture (0), GlowRadius its size (6), and GlowFrom the least brightness that glows (0.2). |
| Menu | block screen menu | NONE | absent | For a page: the menu rows for the keys. |
| Cap | block key cap | NONE | absent | For a page: the Cap of each key that has no Cap and no Press of its own. |
| Lamp | block screen lamp | NONE | absent | For a page: the light that the picture gives. If it is absent, there is none. |
| Backlight | block screen backlight | NONE | absent | For a page: the light behind the keys. If it is absent, there is none. |

## $.Wear.Parts[].Options[].Screen.Sensors: camera sensors

The sensors of a camera or a sight, for example thermal.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Availability | sensor availability: off, toggle or only | NONE | required | "off" has no sensor, "toggle" lets the player switch it, "only" always shows it. |
| Ids | list of sensor preset ids | NONE | ["mcs:thermal"] | The ids of the sensor presets. |
| Zoom | list of zoom stops | NONE | absent | The zoom stops while a sensor is on. If the key is absent, the stops of the camera are used. |
| AimZoom | number 1.0..16.0 | NONE | absent | The magnification while the player holds the use button and a sensor is on. |

## $.Wear.Parts[].Options[].Screen.Lens: screen lens

The glass of a screen on a model.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Reticle | string | NONE | "" | The texture of the reticle. If it is empty, there is no texture. |
| ReticleBlend | reticle blend | NONE | "COVER" | COVER draws the reticle over the picture. LIGHT adds the reticle to the picture as light. |
| SensorSize | integer 0..2048 | PIXELS | 0 | The largest height of the second picture. The screen then shows its separate pixels. 0 has no limit. |
| Vignette | number 0.0..1.0 | SHARE | 0.15 | The darkness at the rim, at a zoom of 4. 1 is black. |
| VignetteFrom | number 0.0..0.99 | SHARE | 0.6 | The share of the radius at which the dark rim starts. |
| VignetteGrowth | number 0.0..2.0 | NONE | 0.5 | How quickly the dark rim grows with the zoom. 0 keeps it the same. |
| GlassTint | list of 3 numbers 0.0..1.0 | NONE | [0.02,0.01,0.035] | The red, green and blue light that the coating adds at one side of the glass. |
| GlassTintFar | list of 3 numbers 0.0..1.0 | NONE | [0.008,0.025,0.02] | The red, green and blue light that the coating adds at the opposite side of the glass. |
| Glint | number 0.0..1.0 | SHARE | 0.04 | The strength of the highlight on the glass. |
| GlintAt | list of 2 numbers -2.0..2.0 | NONE | [-0.45,0.5] | The [x, y] position of the highlight. The rim of the glass is at 1. |
| GlintRadius | number 0.01..4.0 | NONE | 0.45 | The radius of the highlight. The radius of the glass is 1. |

## $.Wear.Parts[].Options[].Screen.Keys[]: screen key

A key on a page screen. The positions are in the pixels of the picture.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the key: the id of a page without its pack, power, range_up, range_down, bright or dim. A key with a different id has no function. |
| Label | string | NONE | "" | The text of the key in the menu. If it is empty, the id shows. |
| X | integer | PIXELS | required | The left edge of the key. |
| Y | integer | PIXELS | required | The top edge of the key. |
| Width | integer 1..256 | PIXELS | 14 | The width of the key. |
| Height | integer 1..256 | PIXELS | 7 | The height of the key. |
| Page | string | NONE | "" | The key operates only while the screen shows this page. If it is empty, the key operates on all pages. |
| Always | boolean | NONE | false | If true, the key also operates while the screen is off. |
| Legend | block key legend | NONE | absent | The text near the key. If it is absent, there is no text. |
| Press | string | NONE | "" | A mechanism of the craft that a press moves in place of a Cap. If it is empty, the key has its Cap. |
| PressTo | string | NONE | "down" | The state that a press sets on the mechanism of Press. A trigger of that mechanism moves the part back. |
| Cap | block key cap | NONE | absent | The part of the model that a press moves. If it is absent, the Cap of the screen applies. With neither, no part moves. |

## $.Wear.Parts[].Options[].Screen.Keys[].Legend: key legend

A text near a key.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| X | integer | PIXELS | required | The horizontal position of the text in the picture. |
| Y | integer | PIXELS | required | The vertical position of the text in the picture. |
| Align | alignment: left, center, right | NONE | "left" | The part of the text that is at X. |
| Text | string | NONE | "" | The text. If it is empty, the label of the key shows. |
| Ink | colour #RRGGBB | NONE | "#7D9E8E" | The colour of the text. |
| Lit | colour #RRGGBB | NONE | "#DDDEDA" | The colour of the text while the screen shows the page of the key. |
| Pages | list of string | NONE | [] | The pages on which the text shows. If it is empty, the text shows on all pages. |

## $.Wear.Parts[].Options[].Screen.Keys[].Cap: key cap

The part of the model that a press of a key moves. The part, its movement and its cue need no other row.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | string | NONE | "" | The bone of the part, without the bone of the screen and the _ before it. If it is empty, it is key_ and the id of the key. Two keys with the same bone share a rocker. |
| Position | vector [x,y,z] | PIXELS | [0.0,0.0,0.0] | How far a press moves the part. |
| Angle | number -360..360 | DEGREES | 0.0 | How far a press turns the part on its X axis. |
| Duration | number 0.01..60 | SECONDS | 0.1 | How long the part moves in one direction. |
| Cue | string | NONE | "" | The cue of a press, a file in cues. It plays at the part. If it is empty, the key has the standard click. |

## $.Wear.Parts[].Options[].Screen.Boot: screen boot

The picture that shows while the screen starts.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Texture | string | NONE | required | The texture of the picture. The game stretches it into Box. |
| Box | rectangle [x, y, width, height] | PIXELS | required | The area of the texture in the picture. |
| Text | string | NONE | "" | The text over the texture. |
| TextY | integer | PIXELS | 0 | The vertical position of the text in the picture. |
| TextFrom | number 0.0..1.0 | NONE | 0.4 | The share of the start time after which the text shows. |
| GroundOnly | boolean | NONE | true | If true, the text shows only while the craft is on the ground. |
| Duration | number 0.01..3600 | SECONDS | 5.0 | How long the screen starts. A mechanism of the craft that Power names has its own time. |

## $.Wear.Parts[].Options[].Screen.Bezel: screen bezel

The frame around a page.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Ground | colour #RRGGBB | NONE | "#151719" | The colour of the frame. |
| Edge | colour #RRGGBB | NONE | "#383B3A" | The colour of the edge of the frame. |
| Window | rectangle [x, y, width, height] | PIXELS | absent | The area of the display in the frame. If it is absent, the page has no separate area. |
| WindowInk | colour #RRGGBB | NONE | "#080B0A" | The colour of the display while it is off. |
| Led | rectangle [x, y, width, height] | PIXELS | absent | The area of the power lamp. If it is absent, there is no lamp. |

## $.Wear.Parts[].Options[].Screen.Menu: screen menu

The menu rows for the keys of a page screen.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Lang | string | NONE | "" | The start of the language key of each row. The id of the key follows it. If it is empty, the label of the key shows. |
| Seats | list of seat id | NONE | [] | The seats that can press the keys. If it is empty, the seats of the screen apply, or all seats of the craft. |
| Range | string | NONE | "" | The range state that the power key sets. If it is empty, the range does not change. |
| Brightness | string | NONE | "" | The brightness state that the power key sets. If it is empty, the brightness does not change. |

## $.Wear.Parts[].Options[].Screen.Cap: key cap

The part of the model that a press of a key moves. The part, its movement and its cue need no other row.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | string | NONE | "" | The bone of the part, without the bone of the screen and the _ before it. If it is empty, it is key_ and the id of the key. Two keys with the same bone share a rocker. |
| Position | vector [x,y,z] | PIXELS | [0.0,0.0,0.0] | How far a press moves the part. |
| Angle | number -360..360 | DEGREES | 0.0 | How far a press turns the part on its X axis. |
| Duration | number 0.01..60 | SECONDS | 0.1 | How long the part moves in one direction. |
| Cue | string | NONE | "" | The cue of a press, a file in cues. It plays at the part. If it is empty, the key has the standard click. |

## $.Wear.Parts[].Options[].Screen.Lamp: screen lamp

The light that the picture of a screen gives. A dark picture gives none.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Light | block Light | NONE | required | The lamp, as Light of a cue. It is on the bone of the screen. |
| Full | number 0.001..1.0 | SHARE | 0.12 | The mean brightness of the picture that gives the full light. |
| Lag | number 0.0..60.0 | SECONDS | 0.2 | The time in which the light follows the picture. |

## $.Wear.Parts[].Options[].Screen.Lamp.Light: Light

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

## $.Wear.Parts[].Options[].Screen.Lamp.Light.Cone: Cone

The cone of a spot light.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number above 0 up to 180 | DEGREES | required | The full angle of the cone. |
| Soft | number 0.0..1.0 | NONE | 0.25 | The part of the cone that becomes dark to its edge. |

## $.Wear.Parts[].Options[].Screen.Lamp.Light.Shape: Shape

The form of a light. Write only one of the keys.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Line | block Line | NONE | absent | The light is a line. |
| Rect | block Rect | NONE | absent | The light is a rectangle. |
| Solid | block Solid | NONE | absent | The light is a box. |

## $.Wear.Parts[].Options[].Screen.Lamp.Light.Shape.Line: Line

A line that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Length | number | PIXELS | required | The length of the line. |
| Width | number | PIXELS | required | The width of the line. |

## $.Wear.Parts[].Options[].Screen.Lamp.Light.Shape.Rect: Rect

A rectangle that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the rectangle. |
| Height | number | PIXELS | required | The height of the rectangle. |

## $.Wear.Parts[].Options[].Screen.Lamp.Light.Shape.Solid: Solid

A box that glows.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Width | number | PIXELS | required | The width of the box. |
| Height | number | PIXELS | required | The height of the box. |
| Depth | number | PIXELS | required | The depth of the box. |

## $.Wear.Parts[].Options[].Screen.Lamp.Light.Profile: Profile

How the brightness changes with the distance and with the angle.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Distance | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the lamp to Radius. |
| Angle | list of number 0 or more | NONE | absent | From 2 to 64 brightness values, at equal steps from the centre of the cone to its edge. |

## $.Wear.Parts[].Options[].Screen.Lamp.Light.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Wear.Parts[].Options[].Screen.Lamp.Light.Laser: Laser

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

## $.Wear.Parts[].Options[].Screen.Lamp.Light.Laser.Line: Line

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

## $.Wear.Parts[].Options[].Screen.Lamp.Light.Laser.Dot: Dot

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

## $.Wear.Parts[].Options[].Screen.Backlight: screen backlight

The light behind the keys. Each Cap has it while the power is on.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Emissive | block Emissive | NONE | required | The glow, as Emissive of a cue. |
| Bones | list of string | NONE | [] | More bones that glow, for example bezel. Write them without the bone of the screen and the _ before them. |

## $.Wear.Parts[].Options[].Screen.Backlight.Emissive: Emissive

How the bones of the cue glow.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| On | number 0.0..1.0 | NONE | 1.0 | The brightness of the glow while the cue holds. |
| Off | number 0.0..1.0 | NONE | 0.0 | The brightness of the glow while the cue does not hold. |
| Texture | non-empty string | NONE | absent | The texture of the glow. If the key is absent, it is the texture of the model with _e at the end of its name. |
| Spread | block Spread | NONE | absent | How the glow becomes weak along the bones. If the key is absent, all of it has the same brightness. |
| Band | block Band | NONE | absent | How much of the glow the eye and night vision see. |

## $.Wear.Parts[].Options[].Screen.Backlight.Emissive.Spread: Spread

How the glow becomes weak along the bones.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Origin | model bone | NONE | absent | The bone where the glow is brightest. If the key is absent, it is the centre of the bones. |
| Falloff | number 0.0..1.0 | NONE | 0.38 | The part of the glow that is lost at the distance Reach. |
| Reach | number above 0 | PIXELS | absent | The distance for Falloff. If the key is absent, it is the farthest point of the bones. |

## $.Wear.Parts[].Options[].Screen.Backlight.Emissive.Band: Band

How much of the light the eye and night vision see.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Visible | number 0 or more | NONE | 0.0 | The part of the light that the eye sees. |
| Infrared | number 0 or more | NONE | 0.0 | The part of the light that only night vision sees. |

## $.Wear.Parts[].Options[].Motion{}[Type=pose]: pose entry

Where the gun is in the view or on the player.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Targets | list of target id | NONE | absent | What the entry moves. If the key is absent, it moves [view]. |
| View | draw path id | NONE | absent | Limits the entry to one picture: the arms in first person or the skeleton in third person. If the key is absent, it acts on both. |
| Off | boolean | NONE | absent | Turns the entry off. |
| Level | level id | NONE | absent | The state that this pose belongs to. If the key is absent, it is the usual pose. |
| Offset | vector [x,y,z] | PIXELS | absent | Moves the gun along the axes of the camera. For the target "root", the axes of the model are used. |
| Rotation | vector [x,y,z] | DEGREES | absent | Turns the gun around the X, Y and Z axes. |

## $.Wear.Parts[].Options[].Motion{}[Type=hold]: hold entry

How the gun moves in the hands: sway, kick and the body of the player.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Targets | list of target id | NONE | absent | What the entry moves. If the key is absent, it moves [view, camera]. |
| View | draw path id | NONE | absent | Limits the entry to one picture: the arms in first person or the skeleton in third person. If the key is absent, it acts on both. |
| Off | boolean | NONE | absent | Turns the entry off. |
| Sway | block sway | NONE | {} | How the gun moves while the player stands, looks and walks. |
| Movement | block hold movement | NONE | {} | The kick of the gun. |
| Body | block body | NONE | {} | How breath, tremor, steps and falls move the gun. |

## $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway: sway

How the gun moves in the hands while the player stands, looks and walks.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number 0.0..45.0 | DEGREES | 0.6 | The size of the slow movement of the gun at rest. |
| Frequency | number 0.0..10.0 | PER_SECOND | 0.25 | How often the slow movement repeats. |
| AimScale | number 0.0..1.0 | NONE | 0.3 | Multiplies the sway while the player aims. |
| Lag | number 0.0..1.0 | SECONDS | 0.04 | How long the gun stays behind when the player turns the view. |
| LagMax | number 0.0..45.0 | DEGREES | 10.0 | The largest angle that the gun stays behind the view. |
| Spring | number 0.2..20.0 | PER_SECOND | 2.2 | How fast the gun follows the hands. |
| Damping | number 0.05..2.0 | NONE | 0.5 | The damping ratio of that movement. |
| BobOffset | number 0.0..16.0 | PIXELS | 0.6 | How far the gun swings at each stride. |
| BobAngle | number 0.0..30.0 | DEGREES | 1.2 | How much the gun rolls at each stride. |
| Stride | number 0.1..20.0 | BLOCKS | 3.2 | The length of one stride. |
| Lean | number 0.0..30.0 | DEGREES | 1.5 | How much the gun leans when the player walks to the side. |
| JumpOffset | number 0.0..4.0 | PIXELS | 0.2 | How far the gun stays behind for each block per second of a speed change, for example in a jump. |
| JumpMax | number 0.0..16.0 | PIXELS | 2.5 | The largest distance that the gun stays behind in a jump. |
| JumpAngle | number 0.0..15.0 | DEGREES | 1.5 | The tilt of the gun for each pixel that it stays behind vertically. |

## $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement: hold movement

The kick of the gun.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Kick | block kick | NONE | {} | How one shot moves the gun. |

## $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement.Kick: kick

How one shot moves the gun.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Duration | number 0.001..10.0 | SECONDS | 0.12 | The time in which the gun goes back and returns. |
| Damping | number 0.05..2.0 | NONE | 0.5 | The damping ratio of the recoil spring. A higher value stops the movement sooner. |
| Vary | number 0.0..1.0 | SHARE | 0.2 | How much the kick changes at random from shot to shot. |
| AimScale | number 0.0..1.0 | NONE | 1.0 | Multiplies the kick while the player aims. |
| HeldMass | number 0.0..200.0 | KG | 0.0 | The mass that holds against the recoil. 0 turns the kick off. |
| HoldRadius | number 0.05..2.0 | BLOCKS | 0.35 | The radius of that mass. A larger radius makes the muzzle rise less. |
| SideShare | number 0.0..1.0 | SHARE | 0.25 | The part of the rise that goes to a random side. |
| React | number 0.0..0.5 | SECONDS | 0.08 | The delay before the hands pull the gun back. |
| ViewShare | number 0.0..1.0 | SHARE | 0.0 | The part of the kick that also turns the camera. |
| Recover | number 0.0..1.0 | SHARE | 0.75 | The part of the camera turn that goes back after the shot. |
| Shape | block kick shape | NONE | {} | Different springs for the movement back, the roll and the drop. |

## $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement.Kick.Shape: kick shape

The movements of one shot, each with its own spring.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Back | number 0.0..10.0 | SECONDS | 0.0 | The time in which the gun goes back and returns. 0 uses Duration of the kick. |
| BackDamping | number 0.0..2.0 | NONE | 0.0 | The damping ratio of the movement back. 0 uses Damping of the kick. |
| BackShare | number 0.0..20.0 | NONE | 1.0 | Multiplies the movement back. |
| RollAngle | number -45.0..45.0 | DEGREES | 0.0 | The roll of the gun for one shot. |
| RollDuration | number 0.0..10.0 | SECONDS | 0.0 | The time in which the gun rolls and returns. 0 uses Duration of the kick. |
| RollDamping | number 0.0..2.0 | NONE | 0.0 | The damping ratio of the roll. 0 uses Damping of the kick. |
| DropOffset | number -64.0..64.0 | PIXELS | 0.0 | How far the gun drops for one shot. |
| DropDuration | number 0.0..10.0 | SECONDS | 0.0 | The time in which the gun drops and returns. 0 uses Duration of the kick. |
| DropDamping | number 0.0..2.0 | NONE | 0.0 | The damping ratio of the drop. 0 uses Damping of the kick. |
| RollSnap | number -1.0..1.0 | NONE | 0.0 | The part of the roll that occurs immediately. A negative value rolls the gun to the other side first. |
| DropSnap | number 0.0..1.0 | NONE | 0.0 | The part of the drop that occurs immediately. |

## $.Wear.Parts[].Options[].Motion{}[Type=hold].Body: body

How the body of the player moves the gun: breath, tremor, steps and falls.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| BreathFrequency | number 0.01..5.0 | PER_SECOND | 0.25 | How often the player breathes. |
| BreathAngle | number 0.0..10.0 | DEGREES | 0.15 | How much one breath raises the muzzle. |
| BreathOffset | number 0.0..8.0 | PIXELS | 0.12 | How far one breath raises the gun. |
| Tired | number 1.0..10.0 | NONE | 2.5 | Multiplies the breath, the sway and the tremor of a tired player. |
| TiredDuration | number 0.1..120.0 | SECONDS | 6.0 | The time of sprint after which the player is fully tired. |
| Rest | number 0.1..120.0 | SECONDS | 8.0 | The time in which a tired player recovers. |
| TremorAngle | number 0.0..5.0 | DEGREES | 0.02 | The size of the fast tremor of the hands. |
| TremorFrequency | number 0.5..30.0 | PER_SECOND | 9.0 | How often the hands tremble. |
| Step | number 0.0..8.0 | PIXELS | 0.3 | How far the gun drops at each step. |
| StepVary | number 0.0..1.0 | SHARE | 0.25 | How much the steps change at random. |
| Wind | number 0.0..15.0 | DEGREES | 0.4 | How much the air shakes the gun in a fall or a glide, at the speed of WindSpeed. |
| WindSpeed | number 1.0..200.0 | BLOCKS_PER_SECOND | 30.0 | The speed in the air at which the shake is equal to Wind. |
| JumpTurn | number 0.0..15.0 | DEGREES | 1.5 | The random turn of the gun when the player jumps or lands. |
| Still | number 0.05..600.0 | SECONDS | 15.0 | The time without an action after which the variable "still" becomes true. Shots do not count as an action. |
| Firing | number 0.05..30.0 | SECONDS | 1.0 | The time after a shot in which the variable "firing" stays true. |
| HeadBob | number 0.0..8.0 | PIXELS | 0.0 | How far the head drops at each step. A value above 0 replaces the vanilla view bobbing. |
| HeadSway | number 0.0..8.0 | PIXELS | 0.0 | How far the head moves to the side at each stride. |
| HeadRoll | number 0.0..5.0 | DEGREES | 0.0 | How much the head rolls at each stride. |
| CarryFrequency | number 0.0..30.0 | PER_SECOND | 0.0 | How fast the gun follows the movement of the head. 0 fixes the gun to the head. |
| CarryDamping | number 0.05..2.0 | NONE | 0.9 | The damping ratio of that movement. |

## $.Wear.Parts[].Options[].Motion{}[Type=clip]: clip entry

A bone whose animation turns the camera.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Targets | list of target id | NONE | absent | What the entry moves. If the key is absent, it moves [camera]. |
| Off | boolean | NONE | absent | Turns the entry off. |
| Bone | string | NONE | absent | The bone that turns the camera. An empty string turns nothing. |

## $.Wear.Parts[].Options[].Motion{}[Type=lean]: lean entry

How blows and the acceleration of the craft move the camera.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Targets | list of target id | NONE | absent | What the entry moves. If the key is absent, it moves [camera]. |
| Off | boolean | NONE | absent | Turns the entry off. |
| Inertia | block inertia | NONE | absent | The spring between the craft and the camera. |

## $.Wear.Parts[].Options[].Motion{}[Type=lean].Inertia: inertia

How blows and the acceleration of the craft move the camera.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Threshold | number | NONE | 1.0 | A change of speed larger than this in one tick kicks the camera, in blocks per second. |
| Pitch | number | NONE | 0.175 | The pitch of the kick for each block per second of change forward or back, in degrees. |
| Heave | number | NONE | 0.385 | The pitch of the kick for each block per second of change up or down, in degrees. |
| Roll | number | NONE | 0.175 | The roll of the kick for each block per second of change to the side, in degrees. |
| Max | number | NONE | 2.75 | The largest angle of the kick on each axis, in degrees. |
| Frequency | number | PER_SECOND | 4.0 | How fast the camera springs back after the kick. |
| Damping | number | NONE | 0.55 | The damping ratio of that spring. |
| Cooldown | number | NONE | 0.25 | The shortest time between two kicks, in seconds. |
| Lean | number | NONE | 0.1575 | The pitch of the camera for each block per second squared of acceleration forward, in degrees. |
| Bank | number | NONE | 0.126 | The roll of the camera for each block per second squared of acceleration to the side, in degrees. |
| LeanFrequency | number | NONE | 1.5 | How fast the camera follows the acceleration, in cycles per second. |
| LeanMax | number | NONE | 1.575 | The largest angle from the acceleration on each axis, in degrees. |
| Rebound | number | NONE | 0.25 | The damping ratio of the kick in a crash. A lower value throws the view back harder. |
| Bump | number | NONE | 0.4 | A vertical change of speed larger than this moves the camera a little, in blocks per second. 0 turns this off. |
| BumpDamping | number | NONE | 0.7 | The damping ratio of that small movement. |
| BumpPitch | number | NONE | 0.063 | The pitch of that small movement for each block per second, in degrees. |

## $.Wear.Parts[].Spare: spare

The looks of the spare copy of a part, for example the next magazine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Options | list of string | NONE | required | The ids of the options. The game picks one at random. An id that you write more than once is picked more often. |
| Swap | condition | NONE | required | When this condition becomes true, the gun takes the look of the spare copy. |

## $.Wear.Parts[].Key: part key

The key that fits the next option of the slot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Name | string | NONE | required | The name of the key, for example key.keyboard.x. |
| When | condition | NONE | absent | The condition for the key. If it is absent, the key always works. |

## $.Wear.Parts[].Rail: rail

A line on which the fitted part slides.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Start | model bone | NONE | required | The bone where the slide starts. |
| End | model bone | NONE | required | The bone where the slide ends. |
| Step | number | PIXELS | 1.0 | How far one step of the mouse wheel moves the part. |
| Options | list of string | NONE | [] | The options that slide. If the list is empty, all options slide. |
| Slots | block rail slots | NONE | absent | Fixed places on the slide. If the key is absent, the part stops at each Step. |

## $.Wear.Parts[].Rail.Slots: rail slots

Fixed places at equal distances on the slide.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Count | integer | NONE | required | The number of places. |
| Default | integer | NONE | required | The place of a part that the player did not move. The first place is 1. |

## $.Wear.Parts[].Holds: limb holds

What each limb holds.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| left_arm | hold | NONE | absent | What the left arm holds. |
| right_arm | hold | NONE | absent | What the right arm holds. |

## $.Wear.Parts[].Holds.left_arm: limb hold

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

## $.Wear.Parts[].Holds.right_arm: limb hold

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

## $.Wear.Hearing: hearing

A headset on the armour.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Slot | string | NONE | required | The slot in Parts that holds the headset. |
| Option | string | NONE | required | The option of the slot that is this headset. |
| Passive | list of 7 numbers | DECIBELS | required | How much the ear cups decrease a sound at 125, 250, 500, 1000, 2000, 4000 and 8000 Hz. |
| Electronic | block headset electronics | NONE | absent | The electronics of the headset. If it is absent, only the ear cups have an effect. |
| Power | block headset cells | NONE | absent | The battery of the headset. If it is absent, the headset needs none. |
| AutoOff | block headset auto-off | NONE | absent | How the headset stops automatically. If it is absent, it does not. |
| Suppression | block headset suppression | NONE | {} | How much the headset decreases the camera shake of a round that passes. |

## $.Wear.Hearing.Electronic: headset electronics

The electronics of the headset.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Steps | list of 4 numbers | DECIBELS | required | The gain for each of the four volume steps, relative to an ear without a headset. |
| WeightedLimit | number | DECIBELS | required | The loudest sound from the headset (A-weighted). |
| Earplug | number | DECIBELS | required | The gain that is added to Steps when the player also wears earplugs. |
| ReleaseFast | number 0.001..60.0 | SECONDS | required | The time in which the sound comes back after a loud sound, when the player selects the fast release. |
| ReleaseSlow | number 0.001..60.0 | SECONDS | required | The time in which the sound comes back after a loud sound, when the player selects the slow release. |
| Bass | number | DECIBELS | 0.0 | The gain of the low frequencies, from 250 Hz down. |
| Treble | number | DECIBELS | 0.0 | The gain of the high frequencies, from 5 kHz up. |

## $.Wear.Hearing.Power: headset cells

The battery of the headset.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Item | string | NONE | required | The id of the item that is the battery. |
| Watts | number 1.0E-4..1000.0 | NONE | required | The power that the headset uses, in watts. |
| LowShare | number 0.0..1.0 | NONE | 0.15 | The share of the charge below which the battery is low. |

## $.Wear.Hearing.AutoOff: headset auto-off

How the headset stops automatically.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Duration | integer 1..1000000 | SECONDS | required | The time without a press after which the headset stops. |
| WarningDuration | integer 0..3600 | SECONDS | 60 | The time before the stop at which the warning starts. |

## $.Wear.Hearing.Suppression: headset suppression

How much the headset decreases the camera shake of a round that passes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Radius | number 0.0..1.0 | NONE | 1.0 | A factor for the distance at which a round that passes shakes the camera. |

## $.Protection: armor protection

What the armour stops, and how a player puts plates in it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Plate | block plate | NONE | absent | What the armour stops without a plate. If it is absent, it stops nothing. |
| Plates | list of block plate slot | NONE | [] | The slots for plates. |
| Insert | block plate insert | NONE | {} | How long it takes to put a plate in. |

## $.Protection.Plate: plate

What an armour or a plate stops.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Class | integer 0..100 | NONE | 0 | The protection class that the tooltip shows. It has no other effect. |
| Thickness | number 0.0..10000.0 | MILLIMETRES | 0.0 | The thickness of the plate. 0 stops nothing. |
| Durability | number 0.0..1000000.0 | NONE | 0.0 | The damage after which the plate has no more effect. 0 has no limit. |
| Ricochet | number 0.0..90.0 | DEGREES | 90.0 | The angle from the normal above which a round ricochets. With 90, no round ricochets. |
| Overmatch | number 0.0..1000.0 | NONE | 3.0 | A round does not ricochet if its penetration is this many times the thickness. |
| Blunt | number 0.0..1.0 | NONE | 0.15 | The share of the damage that the player gets when the plate stops the round. |
| Region | "head" or "torso" | NONE | "torso" | The part of the body that the plate protects: head or torso. |

## $.Protection.Plates[]: plate slot

One slot for a plate.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the slot. |
| Accepts | list of string | NONE | [] | The ids of the items that go into the slot. |
| Facing | number -360.0..360.0 | DEGREES | 0.0 | The direction that the plate protects: 0 is the front, 90 the left, 180 the back and -90 the right. |
| Arc | number 0.0..360.0 | DEGREES | 90.0 | The full angle that the plate protects. |
| Region | "head" or "torso" | NONE | "torso" | The part of the body that the plate protects: head or torso. |
| Label | string | NONE | "" | The translation key of the name of the slot. If it is empty, the id shows. |
| Bone | model bone | NONE | "" | The bone that the item viewer marks for this slot. If it is empty, it marks none. |
| ViewYaw | number -360.0..360.0 | DEGREES | absent | The direction from which the item viewer shows the slot. If it is absent, the direction does not change. |

## $.Protection.Insert: plate insert

How long it takes to put plates in.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Duration | number 0.0..600.0 | SECONDS | 2.0 | The time for each plate. |
| OpenDuration | number 0.0..600.0 | SECONDS | 0.0 | The time to open the vest before the first plate. |
| CloseDuration | number 0.0..600.0 | SECONDS | 0.0 | The time to close the vest after the last plate. |
| Plates | integer 1..16 | NONE | 1 | The number of plates that go in after one press. |
| Hand | platform id or a block with From | NONE | "" | The id of the hand platform that the player holds during this time. If it is empty, there is none. |
| Gap | number 0.0..600.0 | SECONDS | 0.0 | The time between two plates. |

## $.Effects: armor effects

The sounds and the particles of the armour.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Cues | list of cue rows | NONE | [] | The sounds and the particles of a step, a hit and a plate that goes in. |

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

## Removed keys

- $.DisplayName: use General.Name
- $.Slot: use Wear.Slot
- $.Texture: use Model.Texture
- $.BaseWeightGrams: use Body.Mass
- $.MountBone: use Model.MountBone
- $.CookOffOnLethal: use Wear.CookOffOnLethal
- $.Preloaded: use Wear.Preloaded
- $.Projectiles: use Wear.Projectiles
- $.Plate: use Protection.Plate
- $.Plates: use Protection.Plates
- $.Insert: use Protection.Insert
- $.Cues: use Effects.Cues
- $.Bones: use Model.Bones
- $.Parts: use Wear.Parts
- $.Hearing: use Wear.Hearing
- $.Cull: use Model.Cull
- $.Material: use Body.Material
- $.BodyCollision: use Body.Collision.Model
- $.Drop: the ragdoll mod's Shed block sheds a worn piece. Delete this key.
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
- $.Wear.Parts[].Seconds: use Duration
- $.Wear.Parts[].Left: use Holds.left_arm
- $.Wear.Parts[].Attach: delete this key. It had no effect
- $.Wear.Parts[].Options[].Label: use General.Label
- $.Wear.Parts[].Options[].Item: use General.Item
- $.Wear.Parts[].Options[].Icon: use General.Icon
- $.Wear.Parts[].Options[].Fits: use General.Fits
- $.Wear.Parts[].Options[].Tags: use General.Tags
- $.Wear.Parts[].Options[].Grams: use General.Mass
- $.Wear.Parts[].Options[].Texture: use Model.Texture
- $.Wear.Parts[].Options[].Collision: use Model.Collision
- $.Wear.Parts[].Options[].Bone: use Model.Bone
- $.Wear.Parts[].Options[].Bones: use Model.Bones
- $.Wear.Parts[].Options[].HideBones: use Model.HideBones
- $.Wear.Parts[].Options[].ShowBones: use Model.ShowBones
- $.Wear.Parts[].Options[].OffsetPx: use Model.Offset
- $.Wear.Parts[].Options[].Aim: use Use.Aim
- $.Wear.Parts[].Options[].FireControl: use Use.FireControl
- $.Wear.Parts[].Options[].FirePos: use Use.FirePosition
- $.Wear.Parts[].Options[].Handling: use Use.Handling
- $.Wear.Parts[].Options[].Parts: use Use.Parts
- $.Wear.Parts[].Options[].Wall: use Use.Wall
- $.Wear.Parts[].Options[].General.Grams: use Mass
- $.Wear.Parts[].Options[].Model.Bones[].GainDeg: use RotationGain
- $.Wear.Parts[].Options[].Model.Bones[].GainPixels: use TranslationGain
- $.Wear.Parts[].Options[].Model.Bones[].Joint.Kind: use Style
- $.Wear.Parts[].Options[].Model.Bones[].Joint.MinDeg: use MinAngle
- $.Wear.Parts[].Options[].Model.Bones[].Joint.MaxDeg: use MaxAngle
- $.Wear.Parts[].Options[].Model.Bones[].Joint.MaxRateDegPerS: use MaxRate
- $.Wear.Parts[].Options[].Model.Bones[].Joint.MaxTorqueNm: use MaxTorque
- $.Wear.Parts[].Options[].Model.Bones[].Joint.MaxAccelDegPerS2: use MaxAcceleration
- $.Wear.Parts[].Options[].Model.Bones[].Joint.Latch.AtDeg: use At
- $.Wear.Parts[].Options[].Model.Bones[].Joint.Latch.WithinDeg: use Within
- $.Wear.Parts[].Options[].Model.Bones[].Joint.Latch.HoldNm: use HoldTorque
- $.Wear.Parts[].Options[].Model.Bones[].Joint.Latch.PopN: use ReleaseForce
- $.Wear.Parts[].Options[].Model.Bones[].Joint.Raise.Zones[].FromDeg: use Start
- $.Wear.Parts[].Options[].Model.Bones[].Joint.Raise.Zones[].ToDeg: use End
- $.Wear.Parts[].Options[].Model.Bones[].Joint.Raise.Zones[].MinDeg: use MinAngle
- $.Wear.Parts[].Options[].Model.Bones[].Follow.OffsetDeg: use AngleOffset
- $.Wear.Parts[].Options[].Model.Bones[].Follow.MinDeg: use MinAngle
- $.Wear.Parts[].Options[].Model.Bones[].Follow.MaxDeg: use MaxAngle
- $.Wear.Parts[].Options[].Model.Bones[].Swing.Hz: use Frequency
- $.Wear.Parts[].Options[].Model.Bones[].Swing.MaxDeg: use MaxAngle
- $.Wear.Parts[].Options[].Model.Bones[].Swing.SideMaxDeg: use SideMax
- $.Wear.Parts[].Options[].Model.Bones[].Swing.MinDeg: use MinAngle
- $.Wear.Parts[].Options[].Model.Bones[].Detach.ShockN: use ShockForce
- $.Wear.Parts[].Options[].Model.Bones[].Fade.AfterS: use Delay
- $.Wear.Parts[].Options[].Model.Bones[].Fade.OverS: use Duration
- $.Wear.Parts[].Options[].Use.Aim.Seconds: use Duration
- $.Wear.Parts[].Options[].Use.Aim.OutSeconds: use OutDuration
- $.Wear.Parts[].Options[].Use.Aim.Lens.Depth: use ApparentFieldOfView or FieldStop to set the field
- $.Wear.Parts[].Options[].Use.Aim.Lens.EyeBox: use EyePupil to set how far the eye can move
- $.Wear.Parts[].Options[].Use.Aim.Lens.Kind: use Window true, ExitPupil false, ReticleBlend LIGHT and PictureMargin 1.575 for a reflex window
- $.Wear.Parts[].Options[].Use.Aim.Lens.Blend: delete this key, because every lens fades in when the player aims
- $.Wear.Parts[].Options[].Use.Aim.Lens.ApparentFovDeg: use ApparentFieldOfView
- $.Wear.Parts[].Options[].Use.Aim.Lens.EyePupilMm: use EyePupil
- $.Wear.Parts[].Options[].Use.Aim.Lens.ObjectiveMm: use ObjectiveSize
- $.Wear.Parts[].Options[].Use.Aim.Lens.PipMargin: use PictureMargin
- $.Wear.Parts[].Options[].Use.Aim.Lens.SensorPx: use SensorSize
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Moa: use Angle
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.GlowMoa: use GlowAngle
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.MinPx: use MinSize
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.GlowMinPx: use GlowMin
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Ring.Moa: use Angle
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Ring.WidthMoa: use Width
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Ring.Ticks: use Marks
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Ring.TickMoa: use TickAngle
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Ring.TickWidthMoa: use TickWidth
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Ring.GapMoa: use GapAngle
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Rows[].Kind: use Shape
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Rows[].From: use Start
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Rows[].To: use End
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Rangefinder.Rows[].Kind: use Shape
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Rangefinder.Rows[].From: use Start
- $.Wear.Parts[].Options[].Use.Aim.Lens.Dot.Marks.Rangefinder.Rows[].To: use End
- $.Wear.Parts[].Options[].Use.Aim.Blur.Focus.FNumber: use ApertureRatio
- $.Wear.Parts[].Options[].Use.Aim.Blur.Focus.MaxPx: use MaxSize
- $.Wear.Parts[].Options[].Use.Aim.Blur.Focus.SharpPx: use SharpSize
- $.Wear.Parts[].Options[].Use.Aim.Sensors.Mode: use Availability
- $.Wear.Parts[].Options[].Use.Handling.KickShare: use KickScale
- $.Wear.Parts[].Options[].Use.Handling.SwayShare: use SwayScale
- $.Wear.Parts[].Options[].Use.Wall.Seconds: use Timing.Duration
- $.Wear.Parts[].Options[].Use.Wall.Reach: use Movement.Reach
- $.Wear.Parts[].Options[].Use.Wall.Hitbox.OutSeconds: use OutDuration
- $.Wear.Parts[].Options[].Use.Wall.Hitbox.ForceN: use Force
- $.Wear.Parts[].Options[].Use.Wall.Hitbox.TorqueNm: use Torque
- $.Wear.Parts[].Options[].Use.Wall.Hitbox.PressN: use PressForce
- $.Wear.Parts[].Options[].Use.Wall.Hitbox.Support.KickShare: use KickScale
- $.Wear.Parts[].Options[].Use.Wall.Hitbox.Support.SwayShare: use SwayScale
- $.Wear.Parts[].Options[].Use.Wall.Hitbox.Support.Seconds: use Duration
- $.Wear.Parts[].Options[].Rest.Reach: use Movement.Reach
- $.Wear.Parts[].Options[].Rest.MoveBlocks: use Movement.Distance
- $.Wear.Parts[].Options[].Rest.Seconds: use Timing.Duration
- $.Wear.Parts[].Options[].Rest.KickShare: use Movement.KickScale
- $.Wear.Parts[].Options[].Rest.SwayShare: use Movement.SwayScale
- $.Wear.Parts[].Options[].Rest.Spread: use Movement.Spread
- $.Wear.Parts[].Options[].Rest.YawDeg: use Movement.Yaw
- $.Wear.Parts[].Options[].Rest.PitchUpDeg: use Movement.PitchUp
- $.Wear.Parts[].Options[].Rest.PitchDownDeg: use Movement.PitchDown
- $.Wear.Parts[].Options[].Rest.QuickSeconds: use Timing.Quick
- $.Wear.Parts[].Options[].Rest.Movement.KickShare: use KickScale
- $.Wear.Parts[].Options[].Rest.Movement.SwayShare: use SwayScale
- $.Wear.Parts[].Options[].Unload.Reload.Seconds: use Duration
- $.Wear.Parts[].Options[].Unload.Reload.EmptySeconds: use EmptyDuration
- $.Wear.Parts[].Options[].Unload.Reload.RoundSeconds: use RoundDuration
- $.Wear.Parts[].Options[].Unload.Reload.TailSeconds: use Tail
- $.Wear.Parts[].Options[].Unload.Reload.Variants[].Seconds: use Duration
- $.Wear.Parts[].Options[].Eyepiece.Lens.Depth: use ApparentFieldOfView or FieldStop to set the field
- $.Wear.Parts[].Options[].Eyepiece.Lens.EyeBox: use EyePupil to set how far the eye can move
- $.Wear.Parts[].Options[].Eyepiece.Lens.Kind: use Window true, ExitPupil false, ReticleBlend LIGHT and PictureMargin 1.575 for a reflex window
- $.Wear.Parts[].Options[].Eyepiece.Lens.Blend: delete this key, because every lens fades in when the player aims
- $.Wear.Parts[].Options[].Eyepiece.Lens.ApparentFovDeg: use ApparentFieldOfView
- $.Wear.Parts[].Options[].Eyepiece.Lens.EyePupilMm: use EyePupil
- $.Wear.Parts[].Options[].Eyepiece.Lens.ObjectiveMm: use ObjectiveSize
- $.Wear.Parts[].Options[].Eyepiece.Lens.PipMargin: use PictureMargin
- $.Wear.Parts[].Options[].Eyepiece.Lens.SensorPx: use SensorSize
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Moa: use Angle
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.GlowMoa: use GlowAngle
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.MinPx: use MinSize
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.GlowMinPx: use GlowMin
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Ring.Moa: use Angle
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Ring.WidthMoa: use Width
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Ring.Ticks: use Marks
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Ring.TickMoa: use TickAngle
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Ring.TickWidthMoa: use TickWidth
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Ring.GapMoa: use GapAngle
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Rows[].Kind: use Shape
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Rows[].From: use Start
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Rows[].To: use End
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Rangefinder.Rows[].Kind: use Shape
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Rangefinder.Rows[].From: use Start
- $.Wear.Parts[].Options[].Eyepiece.Lens.Dot.Marks.Rangefinder.Rows[].To: use End
- $.Wear.Parts[].Options[].Eyepiece.Power.Watts: use Draw
- $.Wear.Parts[].Options[].Eyepiece.FirstPerson.IpdShare: use EyeSpacingShare
- $.Wear.Parts[].Options[].Eyepiece.Blur.Focus.FNumber: use ApertureRatio
- $.Wear.Parts[].Options[].Eyepiece.Blur.Focus.MaxPx: use MaxSize
- $.Wear.Parts[].Options[].Eyepiece.Blur.Focus.SharpPx: use SharpSize
- $.Wear.Parts[].Options[].Eyepiece.View.RimDark: use Vignette
- $.Wear.Parts[].Options[].Eyepiece.View.RimFrom: use VignetteFrom
- $.Wear.Parts[].Options[].Eyepiece.View.Iris: delete this key, because the tubes switch on when the device is down and Dark is over
- $.Wear.Parts[].Options[].Eyepiece.View.EdgePx: use Edge
- $.Wear.Parts[].Options[].Eyepiece.View.Tubes[].R: use Radius
- $.Wear.Parts[].Options[].Eyepiece.View.AutoGain.Seconds: use Duration
- $.Wear.Parts[].Options[].Screen.FieldDeg: use FieldOfView
- $.Wear.Parts[].Options[].Screen.Hz: use Frequency
- $.Wear.Parts[].Options[].Screen.RangeBlocks: use ViewDistance
- $.Wear.Parts[].Options[].Screen.Px: use Resolution
- $.Wear.Parts[].Options[].Screen.Sensors.Mode: use Availability
- $.Wear.Parts[].Options[].Screen.Lens.SensorPx: use SensorSize
- $.Wear.Parts[].Options[].Screen.Keys[].W: use Width
- $.Wear.Parts[].Options[].Screen.Keys[].H: use Height
- $.Wear.Parts[].Options[].Screen.Lamp.Light.Laser.Mrad: use Divergence, degrees (Mrad x 0.0573)
- $.Wear.Parts[].Options[].Screen.Lamp.Light.Laser.MinPx: use MinSize
- $.Wear.Parts[].Options[].Screen.Lamp.Light.Laser.DotPx: use DotSize
- $.Wear.Parts[].Options[].Screen.Lamp.Light.Laser.GlareDeg: use Glare
- $.Wear.Parts[].Options[].Screen.Lamp.Light.Laser.Dot.CorePx: use CoreSize
- $.Wear.Parts[].Options[].Screen.Lamp.Light.Laser.Dot.GlowPx: use GlowSize
- $.Wear.Parts[].Options[].Screen.Lamp.Light.Laser.Dot.RingPx: use RingSize
- $.Wear.Parts[].Options[].Screen.Backlight.Emissive.Spread.From: use Origin
- $.Wear.Parts[].Options[].Motion{}[Type=pose].Kind: use Type
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Kick: use Movement.Kick
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Kind: use Type
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.Deg: use Angle
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.Hz: use Frequency
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.LagSeconds: use Lag
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.LagMaxDeg: use LagMax
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.SpringHz: use Spring
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.BobPx: use BobOffset
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.BobDeg: use BobAngle
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.LeanDeg: use Lean
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.JumpPx: use JumpOffset
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.JumpMaxPx: use JumpMax
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.JumpDeg: use JumpAngle
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Sway.AimShare: use AimScale
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement.Kick.Seconds: use Duration
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement.Kick.HoldKg: use HeldMass
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement.Kick.ReactSeconds: use React
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement.Kick.AimShare: use AimScale
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement.Kick.Shape.BackSeconds: use Back
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement.Kick.Shape.RollDeg: use RollAngle
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement.Kick.Shape.RollSeconds: use RollDuration
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement.Kick.Shape.DropPx: use DropOffset
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Movement.Kick.Shape.DropSeconds: use DropDuration
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.BreathHz: use BreathFrequency
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.BreathDeg: use BreathAngle
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.BreathPx: use BreathOffset
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.TiredSeconds: use TiredDuration
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.RestSeconds: use Rest
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.TremorDeg: use TremorAngle
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.TremorHz: use TremorFrequency
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.StepPx: use Step
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.WindDeg: use Wind
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.JumpTurnDeg: use JumpTurn
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.StillSeconds: use Still
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.FiringSeconds: use Firing
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.HeadBobPx: use HeadBob
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.HeadSwayPx: use HeadSway
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.HeadRollDeg: use HeadRoll
- $.Wear.Parts[].Options[].Motion{}[Type=hold].Body.CarryHz: use CarryFrequency
- $.Wear.Parts[].Options[].Motion{}[Type=clip].Kind: use Type
- $.Wear.Parts[].Options[].Motion{}[Type=lean].Kind: use Type
- $.Wear.Parts[].Options[].Motion{}[Type=lean].Inertia.LeanHz: use LeanFrequency
- $.Wear.Parts[].Rail.From: use Start
- $.Wear.Parts[].Rail.To: use End
- $.Wear.Parts[].Rail.StepPx: use Step
- $.Wear.Parts[].Holds.left_arm.DepthPx: use Depth
- $.Wear.Parts[].Holds.left_arm.SlidePx: use Slide
- $.Wear.Parts[].Holds.left_arm.PalmDeg: use Palm
- $.Wear.Parts[].Holds.right_arm.DepthPx: use Depth
- $.Wear.Parts[].Holds.right_arm.SlidePx: use Slide
- $.Wear.Parts[].Holds.right_arm.PalmDeg: use Palm
- $.Wear.Hearing.Electronic.StepsDb: use Steps
- $.Wear.Hearing.Electronic.LimitDbA: use WeightedLimit
- $.Wear.Hearing.Electronic.EarplugDb: use Earplug
- $.Wear.Hearing.Electronic.BassDb: use Bass
- $.Wear.Hearing.Electronic.TrebleDb: use Treble
- $.Wear.Hearing.AutoOff.Seconds: use Duration
- $.Wear.Hearing.AutoOff.WarnSeconds: use WarningDuration
- $.Protection.Plate.Mm: use Thickness
- $.Protection.Plate.RicochetDeg: use Ricochet
- $.Protection.Plates[].FacingDeg: use Facing
- $.Protection.Plates[].ArcDeg: use Arc
- $.Protection.Insert.Seconds: use Duration
- $.Protection.Insert.OpenSeconds: use OpenDuration
- $.Protection.Insert.CloseSeconds: use CloseDuration
- $.Protection.Insert.GapSeconds: use Gap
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
