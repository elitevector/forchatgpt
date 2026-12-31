# projectiles

## $: projectile

A round: a bullet, a shell, a bomb or a missile.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| General | block General | NONE | required | The name and the texts of the round, and its item. |
| Type | string | NONE | "warhead" | The id of the behaviour at the explosion. |
| Settings | object | NONE | absent | The settings of a behaviour of an add-on. The mod of the behaviour declares the keys. This key is permitted only beside the id of an add-on, for example mymod:nova. |
| Model | block round model | NONE | absent | The model of the round and its texture. If the key is absent, the round has no model. |
| Body | block projectile body | NONE | {} | The mass and the shape of the round. |
| Rules | block projectile rules | NONE | required | What a hit and an explosion of the round do. |
| Motion | block projectile motion | NONE | {} | How the round moves. |
| World | block projectile world | NONE | {} | How long the round stays in the world, and how far away players see it. |
| Effects | block projectile effects | NONE | {} | The sounds, the particles and the look of the round. |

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

## $.Model: round model

The model of a round, its texture and the bones that are drawn.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| File | string | NONE | required | The model file, relative to the pack. |
| Texture | string | NONE | required | The texture file, relative to the pack. |
| Clips | string | NONE | "" | The animation file of the clips that have only "#name". |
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

## $.Body: projectile body

The mass and the shape of the round.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Mass | number 0..100 | KG | 1.0 | The mass of the round. It also adds to the mass of the craft. |
| Collision | block collision | NONE | absent | The collision shape of the round. If it is absent, the model gives the shape. |
| PartHealth | block part health | NONE | absent | The health of the round while it is on a mount. If it is absent, it is 200. |
| Crush | number 1.0..1.0E7 | NEWTONS | absent | The force that destroys the round when it is between two bodies. If it is absent, no force does this. |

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

## $.Body.PartHealth: part health

The health of the round while it is on a mount.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Health | integer 1..2147483647 | NONE | 200 | The health of the round. |

## $.Rules: projectile rules

What a hit and an explosion of the round do.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Stats | block stats | NONE | required | The damage of the explosion. |
| Warhead | block warhead | NONE | {} | What the explosion does. If it is absent, the round has no warhead. |
| Fuze | block fuze | NONE | {"Impact":{}} | When the round explodes. |
| Kinetic | block kinetic | NONE | absent | The damage of a direct hit from the energy of the round. If it is absent, a direct hit has a damage of 0.5. |
| PenetrationDepth | number 0..10000 | MILLIMETRES | 0.0 | The thickness of a worn plate that a direct hit goes through at a right angle. With 0, each plate stops the round. |
| Penetration | block penetration | NONE | absent | How the round goes through blocks and bodies. |
| Ricochet | block ricochet | NONE | absent | How the round ricochets. |
| Blow | block blow | NONE | absent | How strongly the round pushes and injures a body. |
| ArmorClass | armour class id | NONE | "mcs:open" | The highest armour class that a direct hit damages. |

## $.Rules.Stats: stats

The damage of the explosion.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| LethalRange | number 0..8 | BLOCKS | 1.5 | The radius in which the fragments have their full damage. |
| BaseDamage | number 0.0..100.0 | NONE | 10.0 | The damage of a fragment for an explosion with no power. |
| ScaleDamage | number 0.0..50.0 | NONE | 3.0 | The damage that is added for each unit of explosion power. |
| DamageCap | number 0.0..200.0 | NONE | 60.0 | The largest damage to one entity that the explosion does not kill immediately. |
| BlastRadius | number 0.0..32.0 | BLOCKS | 10.0 | The radius of the blast. |
| BlastDamage | number 0.0..200.0 | NONE | 40.0 | The damage of the blast at the edge of KillZone. |
| KillZone | number 0..16 | BLOCKS | 2.0 | The radius in which the blast kills. |
| BlockPower | number 0.0..2.0 | NONE | 0.0 | How many blocks the explosion breaks, as a factor. 0 breaks none. |
| OpensDoors | boolean | NONE | true | If true, the blast opens doors. |
| ExplosionSound | boolean | NONE | true | If false, an explosion without a sound in its cues has no sound. |

## $.Rules.Warhead: warhead

What the explosion does. All the blocks that are present apply at the same time.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Blast | block blast | NONE | absent | The blast of a usual explosive. |
| Fragmentation | block fragmentation | NONE | absent | The fragments of the explosion. |
| Thermobaric | block thermobaric | NONE | absent | The blast of a thermobaric warhead. |
| ShapedCharge | block shaped charge | NONE | absent | A jet that goes through armour. |
| Incendiary | block incendiary | NONE | absent | A fire around the explosion. |
| ArmorPiercing | block armor piercing | NONE | absent | The power of the jet, and the damage to a vehicle from a different mod. |
| ContactDamage | number 0.0..1000000.0 | NONE | absent | The damage to the hull of the craft that the round touches when it explodes. If it is absent, the damage of KillZone applies. |
| Wave | block wave | NONE | absent | How the wave of ChargeMass throws bodies, entities and vehicles. If it is absent, each default of the block applies. |
| Cluster | block cluster | NONE | absent | The round throws out children, for example mines or small bombs. |

## $.Rules.Warhead.Blast: blast

The blast of a usual explosive.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Power | number 0.0..10.0 | NONE | 4.0 | The power of the explosion. The damage of the fragments also uses it. |
| BlastRadius | number 0.0..32.0 | BLOCKS | 10.0 | The radius of the blast. |
| KillZone | number 0.0..16.0 | BLOCKS | 2.0 | The radius in which the blast kills. |
| BlastDamage | number 0.0..200.0 | NONE | 40.0 | The damage of the blast at the edge of KillZone. |
| ChargeMass | number 0.0..1000.0 | KG | 0.0 | The mass of the explosive. It gives the push of the block Wave. With 0, the explosion pushes nothing. |
| ArmorClass | armour class id | NONE | absent | The highest armour class whose hull the blast damages. The damage is ContactDamage at the hull and 0 at KillZone. If the key is absent, the blast only pushes crafts. |

## $.Rules.Warhead.Fragmentation: fragmentation

The fragments of the explosion.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Count | integer 8..2048 | NONE | 128 | The number of fragments. |
| LethalRange | number 0.0..8.0 | BLOCKS | 1.5 | If Reach is absent, this distance and the power give the distance that a fragment flies. |
| Power | number 0.0..10.0 | NONE | 1.0 | The power for the damage of the fragments if the warhead has no Blast. |
| HalfAngle | number 0.0..180.0 | DEGREES | absent | The largest angle between a fragment and the direction of flight. If it is absent, the fragments go in all directions. |
| Reach | number 0.5..256.0 | BLOCKS | absent | The distance that a fragment flies. If it is absent, LethalRange and the power give it. |
| SpeedLoss | number 0.0..1.0 | NONE | 0.0 | The share of its speed that a fragment loses in each block. |
| PenetrationDepth | number 0.0..1000.0 | MILLIMETRES | 0.0 | The thickness of a worn plate that a fragment goes through at a right angle. With 0, each plate stops it. |
| Mass | number 0..1 | KG | 0.0 | The mass of one fragment. With 0, the fragments push nothing. |
| Speed | number 0.0..5000.0 | BLOCKS_PER_SECOND | 0.0 | The speed of a fragment at the explosion. With 0, the fragments push nothing. |
| ArmorClass | armour class id | NONE | "mcs:open" | The highest armour class that a fragment damages. |

## $.Rules.Warhead.Thermobaric: thermobaric

The blast of a thermobaric warhead.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Power | number 1.0..10.0 | NONE | 4.0 | The power of the explosion. |
| BlastRadius | number 0.0..32.0 | BLOCKS | 10.0 | The radius of the blast. |
| KillZone | number 0.0..16.0 | BLOCKS | 2.0 | The radius in which the blast kills. |
| BlastDamage | number 0.0..200.0 | NONE | 40.0 | The damage of the blast at the edge of KillZone. |
| ChargeMass | number 0.0..1000.0 | KG | 0.0 | The mass of the explosive. It gives the push of the block Wave. With 0, the explosion pushes nothing. |
| ArmorClass | armour class id | NONE | absent | The highest armour class whose hull the blast damages. The damage is ContactDamage at the hull and 0 at KillZone. If the key is absent, the blast only pushes crafts. |

## $.Rules.Warhead.ShapedCharge: shaped charge

A jet that goes through armour.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| JetLength | number 0.0..64.0 | BLOCKS | 14.0 | The largest distance that the jet goes. |
| JetRadius | number 0.05..4.0 | BLOCKS | 0.4 | The distance from the jet in which it kills. |
| Tandem | boolean | NONE | false | If true, reactive armour does not stop the jet. |

## $.Rules.Warhead.Incendiary: incendiary

A fire around the explosion.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FireChance | number 0.0..1.0 | NONE | 0.6 | The probability that a target in the radius starts to burn. |
| FireRadius | number 0.0..32.0 | BLOCKS | 3.0 | The radius in which targets start to burn. |
| Burn | integer 1..60 | SECONDS | 8 | How long an entity burns. |
| IgnitesBlocks | boolean | NONE | true | If false, only entities burn. |

## $.Rules.Warhead.ArmorPiercing: armor piercing

The power of the jet, and the damage to a vehicle from a different mod.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| PenetrationPower | number 0.0..1000.0 | NONE | 20.0 | The power that the jet has for blocks. |
| VehicleDamage | number 0.0..1000000.0 | NONE | 200.0 | The damage to a vehicle from a different mod at a very short distance. |

## $.Rules.Warhead.Wave: wave

The blast wave: an invisible sphere that grows from the explosion and throws bodies, entities and vehicles. ChargeMass gives its force. It does no damage. A block or a vehicle stops it. The blocks near the charge send more of it in the open directions.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| PushScale | number 0.0..100.0 | NONE | 1.0 | Multiplies the push. With 1, the push is that of the mass in ChargeMass. With 0, the wave pushes nothing. |
| Reach | number 0.5..128.0 | BLOCKS | absent | The distance at which the wave ends. The push decreases to 0 there. If the key is absent, ChargeMass gives the distance: 8 blocks for 1 kg, 16 blocks for 8 kg. |
| Speed | number 1.0..10000.0 | BLOCKS_PER_SECOND | 340.0 | How fast the sphere grows. The damage of the explosion does not wait for it. |
| MaxThrowSpeed | number 0.0..1000.0 | BLOCKS_PER_SECOND | 20.0 | The greatest speed that the wave gives a thing, at the place that it strikes. It limits the flight of a person or a light vehicle on a mine. A living thing gets 60 % of it at most. With 0, the wave pushes nothing. |
| Focus | block focus | NONE | absent | The direction of a charge that has one of its own. If the key is absent, the charge has no direction of its own. |

## $.Rules.Warhead.Wave.Focus: focus

A cone that gets more of the charge, for example a mine that points up. The other directions get less.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Direction | direction: up, flight | NONE | "up" | The direction of the cone. With up, it points away from the ground. With flight, it points along the flight of the round. |
| HalfAngle | number 15.0..180.0 | DEGREES | 45.0 | The largest angle between the direction and the edge of the cone. |
| Share | number 0.0..1.0 | SHARE | 0.5 | The share of the charge that goes in the cone. The rest goes in all directions. With 0, the cone has no effect. |

## $.Rules.Warhead.Cluster: cluster

The round throws out children when it explodes: rounds that explode, or objects that stay. Write Round or Object.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Round | projectile id or a block with From | NONE | absent | The round that each child is. It explodes where it lands. Write {"From": "<id>", ...} to change that round. A round cannot be its own child. |
| Object | object id or a block with From | NONE | absent | The object that each child is. It stays where it lands, for example a mine. Write {"From": "<id>", ...} to change it. |
| Count | integer 1..256 | NONE | 1 | The number of children. |
| Speed | number 0.0..500.0 | BLOCKS_PER_SECOND | 10.0 | The speed that the charge gives to a child. |
| Direction | direction: up, flight | NONE | absent | The direction of the cone of the children. With up, it points away from the ground. With flight, it points along the flight of the round. If it is absent, the children go in all directions. |
| HalfAngle | number 0.0..180.0 | DEGREES | absent | The largest angle between Direction and the way of a child. If it is absent, it is 45. Write it only with Direction. |
| SpeedShare | number 0.0..1.0 | SHARE | 1.0 | The share of the speed of the round that a child keeps. |
| Fuse | number 0..60, rounded to a tick (1/20) | SECONDS | absent | The time from the explosion of the round to the explosion of a child, also in the air. If it is absent, a child explodes when it lands. Only for Round. |
| Line | block line | NONE | absent | The children do not fly. They lie on the ground in a line, and they explode at the same time after Fuse. |

## $.Rules.Warhead.Cluster.Line: line

The children lie on the ground in a line.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Length | number 0.5..256.0 | BLOCKS | required | The length of the line. It goes from the explosion back along the way of the round, at even distances. |

## $.Rules.Fuze: fuze

When the round explodes. The first fuze that applies explodes the round.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| ArmingDelay | number 0.0..30.0 | SECONDS | 0.15 | The time after the release in which the round cannot explode. |
| Impact | block impact fuze | NONE | absent | The round explodes when it hits something. If it is absent, it explodes at each contact, but not with Inert. |
| Timer | block timer fuze | NONE | absent | The round explodes a set time after its release. |
| Airburst | block airburst fuze | NONE | absent | The round explodes at the time that the fire control sets. |
| Proximity | block proximity fuze | NONE | absent | The round explodes when a target is near. |
| Damage | block damage fuze | NONE | absent | The round explodes when it has no more health while it is on a mount. |
| Chain | block chain fuze | NONE | absent | An explosion near the round explodes it. If it is absent, an explosion does not explode the round. |
| Inert | block inert fuze | NONE | absent | The round never explodes. |

## $.Rules.Fuze.Impact: impact fuze

The round explodes when it hits something.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Actuation | number 0.0..100.0 | BLOCKS_PER_SECOND | 0.0 | The lowest speed of a hit at which the round explodes. With 0, it explodes at each contact. |

## $.Rules.Fuze.Timer: timer fuze

The round explodes a set time after its release.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Fuse | number 0.05..30, rounded to a tick (1/20) | SECONDS | 4.0 | The time from the release to the explosion. |

## $.Rules.Fuze.Airburst: airburst fuze

The round explodes at the time that the fire control sets.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| TimeError | number 0..1 | SECONDS | 0.0 | The error of the fuze time (one standard deviation). |

## $.Rules.Fuze.Proximity: proximity fuze

The round explodes when a target is near.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Radius | number 0.0..32.0 | BLOCKS | 3.0 | The distance to a target at which the round explodes. |
| TargetsLivingEntities | boolean | NONE | true | If true, players and mobs are targets. |
| TargetsCraft | boolean | NONE | true | If true, crafts are targets. |

## $.Rules.Fuze.Damage: damage fuze

The round explodes when it has no more health while it is on a mount.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|

## $.Rules.Fuze.Chain: chain fuze

An explosion near the round explodes it, also when the round lies on the ground, hangs on a craft or is a dropped item.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Reach | number 0.0..32.0 | BLOCKS | 1.0 | The distance to an explosion of 1 kg that explodes this round. It grows with the cube root of the ChargeMass of the explosion: two times as far for 8 kg. A block does not stop it. |

## $.Rules.Fuze.Inert: inert fuze

The round never explodes. Do not write it together with other fuzes.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|

## $.Rules.Kinetic: kinetic

The damage of a direct hit from the energy of the round.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| DamageRate | number 0..1000 | NONE | required | The damage for each kilojoule of energy. |

## $.Rules.Penetration: penetration

How a round goes through blocks and bodies. The keys of a round replace the same keys of its preset.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | string | NONE | "" | The id of the preset from which this block starts. If it is absent, a round uses mcs:default. |
| Power | number 0..10000 | NONE | 0.0 | The power that the round has for blocks and bodies. 0 goes through nothing. |
| Materials | block penetration materials | NONE | {} | The power that the round loses in one block of each type of material. |
| Blocks | map of number 0..1000000000 | NONE | {} | The power that the round loses in one block, by block id or #tag. It has priority over Materials. |
| Breaks | list of material family, block id or #tag | NONE | [] | The blocks that the round breaks when it goes through them: types of material, block ids and #tags. |

## $.Rules.Penetration.Materials: penetration materials

The power that a round loses in one block of each type of material. flesh is the body of an entity.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| stone | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the stone material. |
| metal | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the metal material. |
| wood | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the wood material. |
| dirt | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the dirt material. |
| clay | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the clay material. |
| glass | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the glass material. |
| blank | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the blank material. |
| sand | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the sand material. |
| gravel | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the gravel material. |
| grass | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the grass material. |
| snow | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the snow material. |
| ice | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the ice material. |
| leaves | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the leaves material. |
| lava | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the lava material. |
| water | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the water material. |
| wool | number 0..1000000000 | NONE | absent | The power that a round loses in one block of the wool material. |
| flesh | number 0..1000000000 | NONE | absent | The power that a round loses in one block of a body. |

## $.Rules.Ricochet: ricochet

How the round ricochets, and from which blocks.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Restitution | number 0..1 | NONE | 0.3 | The share of its speed towards the surface with which the round comes back. |
| Friction | number 0..10 | NONE | 0.2 | The friction of the surface. A higher value makes the round slower. |
| TracerOut | number 0..60 | SECONDS | absent | How long the tracer burns after the first ricochet. If it is absent, the ricochet does not stop the tracer. |
| Ground | number 0..90 | DEGREES | 0.0 | The largest angle to the surface of a block at which the round ricochets. With 0, the round does not ricochet from blocks. |
| Materials | map of material to degrees 0..90 | DEGREES | {} | The value of Ground for each type of material. |
| Scatter | number 0..45 | DEGREES | 0.0 | The largest random angle that is added when the round ricochets from a block. |
| Chance | number 0..1 | NONE | 1.0 | The probability of a ricochet when the angle permits one. |

## $.Rules.Blow: blow

How strongly the round pushes and injures a body.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| PushScale | number 0..100 | NONE | 1.0 | The share of its momentum with which the round pushes the body. |
| ImpulseScale | number 0..100 | NONE | 1.0 | A factor for the effect of the hit on the motion of the body. |
| TearScale | number 0..100 | NONE | 1.0 | A factor for the force that can tear off a part of the body. |

## $.Motion: projectile motion

How the round moves.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Propulsion | block propulsion | NONE | absent | The engines of the round. |
| Drop | block drop | NONE | absent | How the round falls after its release. If it is absent, a craft cannot drop the round. |
| Deflect | block deflect | NONE | absent | How a player can hit the round away. If it is absent, this is not possible. |
| Grenade | block grenade | NONE | absent | The round bounces and rolls. If it is absent, the round explodes on contact. |
| HangSwing | block hang swing | NONE | absent | How the round swings below its mount. If it is absent, only a grenade swings. |
| Launch | block launch | NONE | absent | How a tube or a gun fires the round. If it is absent, a mount cannot fire it. |
| Guidance | block guidance | NONE | absent | How the round steers. If it is absent, the round does not steer. |

## $.Motion.Propulsion: propulsion

The engines of the craft and their batteries and fuel tanks.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Stores | list of block store | NONE | [] | The batteries and the fuel tanks. |
| Units | list of block unit | NONE | [] | The engines with their gearboxes and what they turn. |
| RotorTransmission | boolean | NONE | false | One shaft connects the two rotors of a helicopter. It needs two units: first the main rotor, then the tail rotor or a second main rotor. |
| AutoRotorBrake | boolean | NONE | false | On the ground, a brake stops the rotor after the engine stops. It needs RotorTransmission. |
| CoastShafts | boolean | NONE | false | The propellers continue to turn after the player leaves the craft, until they stop. |

## $.Motion.Propulsion.Stores[]: store

A battery or a fuel tank.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The id of the store. Engines and gauges use it. |
| Resource | string | NONE | required | What the store holds: "battery" or "fuel". |
| Slot | boolean | NONE | false | The battery is an item that the player puts into the craft. The values of the item then replace the values here. |
| Cells | integer 0..24 | NONE | 0 | The number of battery cells in series. |
| Capacity | number 0..1000000 | MAH | 0.0 | The charge of the full battery. |
| FullVoltagePerCell | number 1..10 | VOLTS | 4.2 | The voltage of a full cell. |
| EmptyVoltagePerCell | number 1..10 | VOLTS | 3.3 | The voltage of an empty cell. |
| ResistancePerCell | number 0..1000 | MILLIOHMS | 3.0 | The resistance of a cell. |
| Fuel | string | NONE | "" | The id of the fuel. If it is empty, each fuel is correct. |
| Volume | number 0..100000 | LITRES | 0.0 | The volume of the tank. |
| Initial | number 0..100000 | LITRES | 0.0 | The fuel in the tank of a new craft. |

## $.Motion.Propulsion.Units[]: unit

One engine, its gearbox and what it turns.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Engine | engine id or Type: electric, piston, diesel, turboshaft, turbojet, rocket | NONE | required | The engine: an id of a file in engines, or a block. |
| Gearbox | gearbox id or block gearbox | NONE | absent | The gearbox: an id of a file in gearboxes, or a block. If the key is absent, the engine turns the drives directly. |
| Drives | list of propulsor id or Type: propeller, nozzle, track, wheel, water | NONE | [] | What the engine turns: ids of files in propulsors, or blocks. |
| Spin | integer -1..1 | NONE | absent | The direction of the turn for propellers without their own Spin: 1 or -1. |
| Ignition | "switch", "launch" or a block with When or Delay | NONE | "switch" | When the engine can run: "switch" is at all times, "launch" is after the launch, a When block is while its condition is true, and a Delay block is from that time after the launch. |
| Module | block module | NONE | absent | Makes the engine a part that takes damage. |

## $.Motion.Propulsion.Units[].Engine[Type=electric]: electric engine

An electric motor with its speed controller.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Drive | block Drive | NONE | required | The power, the speeds and the battery. |
| Electric | block Electric | NONE | {} | The electrical values of the motor. |
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | {} | The times to start and to stop. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Drive: Drive

The power, the speeds and the battery.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Power | number 0..1000000 | KILOWATTS | absent | The power of the engine. If the key is absent, it is 0. |
| Revs | block Revs | NONE | required | The speeds of the engine. |
| Inertia | number 0..1000 | KG_M2 | absent | How strongly the rotor resists a change of speed. If the key is absent, it is 0. |
| Reversible | boolean | NONE | false | The motor can also turn in the other direction. |
| Store | string | NONE | required | The id of the battery in Stores. |
| SpeedConstant | number 1..100000 | RPM_PER_VOLT | required | How fast the motor turns for each volt without a load. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Drive.Revs: Revs

The speeds of the engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Idle | number 0..1000000 | RPM | absent | The speed at idle. If the key is absent, it comes from the type of the engine. |
| Max | number 1..1000000 | RPM | required | The highest speed. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Electric: Electric

The electrical values of the motor.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Resistance | number 0.1..10000 | MILLIOHMS | absent | The resistance of the motor and its controller. If the key is absent, it comes from SpeedConstant. |
| NoLoadCurrent | number 0..50 | AMPERES | 1.0 | The current without a load. |
| MaxCurrent | number 0.1..2000 | AMPERES | 60.0 | The largest current. |
| ControllerEfficiency | number 0.1..1 | NONE | 0.95 | The part of the power that the speed controller gives to the motor. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 60.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 30.0 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[]: particle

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

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds: sound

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

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot: pilot sound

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

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Motion.Propulsion.Units[].Engine[Type=electric].Timing: Timing

The times to start and to stop.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| StartDuration | number 0..60 | SECONDS | 0.0 | How long a start takes. The engine gives no power until it ends. 0 starts immediately. |
| StopDuration | number 0..60 | SECONDS | 0.0 | How long a stop takes. The player cannot start the engine until it ends. 0 stops immediately. |

## $.Motion.Propulsion.Units[].Engine[Type=piston]: piston engine

A petrol engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Drive | block Drive | NONE | required | The power, the speeds and the fuel. |
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | {} | The times to start and to stop. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Drive: Drive

The power, the speeds and the fuel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Power | number 0.01..100000 | KILOWATTS | required | The power of the engine. |
| Revs | block Revs | NONE | required | The speeds of the engine. |
| Inertia | number 0..1000 | KG_M2 | absent | How strongly the engine resists a change of speed. If the key is absent, it comes from Power. |
| Store | string | NONE | required | The id of the fuel tank in Stores. |
| Consumption | number 50..2000 | GRAMS_PER_KWH | 350.0 | How much fuel the engine burns for its power. |
| Friction | number 0..1 | NONE | 0.08 | The part of the largest torque that friction takes at the highest speed. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Drive.Revs: Revs

The speeds of the engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Idle | number 0..1000000 | RPM | absent | The speed at idle. If the key is absent, it comes from the type of the engine. |
| PeakTorque | number 1..1000000 | RPM | absent | The speed with the largest torque. If the key is absent, it comes from Max. |
| Max | number 1..1000000 | RPM | required | The highest speed. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 250.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 20.0 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[]: particle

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

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds: sound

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

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot: pilot sound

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

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Motion.Propulsion.Units[].Engine[Type=piston].Timing: Timing

The times to start and to stop.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| StartDuration | number 0..60 | SECONDS | 0.0 | How long a start takes. The engine gives no power until it ends. 0 starts immediately. |
| StopDuration | number 0..60 | SECONDS | 0.0 | How long a stop takes. The player cannot start the engine until it ends. 0 stops immediately. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel]: diesel engine

A diesel engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Drive | block Drive | NONE | required | The power, the speeds and the fuel. |
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | {} | The times to start and to stop. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Drive: Drive

The power, the speeds and the fuel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Power | number 0.01..100000 | KILOWATTS | required | The power of the engine. |
| Revs | block Revs | NONE | required | The speeds of the engine. |
| Inertia | number 0..1000 | KG_M2 | absent | How strongly the engine resists a change of speed. If the key is absent, it comes from Power. |
| Store | string | NONE | required | The id of the fuel tank in Stores. |
| Consumption | number 50..2000 | GRAMS_PER_KWH | 220.0 | How much fuel the engine burns for its power. |
| Friction | number 0..1 | NONE | 0.08 | The part of the largest torque that friction takes at the highest speed. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Drive.Revs: Revs

The speeds of the engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Idle | number 0..1000000 | RPM | absent | The speed at idle. If the key is absent, it comes from the type of the engine. |
| PeakTorque | number 1..1000000 | RPM | absent | The speed with the largest torque. If the key is absent, it comes from Max. |
| Max | number 1..1000000 | RPM | required | The highest speed. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 350.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 20.0 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[]: particle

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

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds: sound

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

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot: pilot sound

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

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Motion.Propulsion.Units[].Engine[Type=diesel].Timing: Timing

The times to start and to stop.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| StartDuration | number 0..60 | SECONDS | 0.0 | How long a start takes. The engine gives no power until it ends. 0 starts immediately. |
| StopDuration | number 0..60 | SECONDS | 0.0 | How long a stop takes. The player cannot start the engine until it ends. 0 stops immediately. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft]: turboshaft engine

A gas turbine that turns a shaft, for example in a helicopter.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Drive | block Drive | NONE | required | The power, the speeds and the fuel. |
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | {} | The times to start, to stop and to change speed. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Drive: Drive

The power, the speeds and the fuel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Power | number 0.01..1000000 | KILOWATTS | required | The power of the engine. |
| Revs | block Revs | NONE | required | The speeds of the engine. |
| Store | string | NONE | required | The id of the fuel tank in Stores. |
| IdleGas | number 0..1 | NONE | 0.6 | The power of the gas generator at idle, as a part of its full power. |
| Consumption | number 50..2000 | GRAMS_PER_KWH | 400.0 | How much fuel the engine burns for its power. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Drive.Revs: Revs

The speeds of the engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Idle | number 0..1000000 | RPM | absent | The speed at idle. If the key is absent, it comes from the type of the engine. |
| Max | number 1..1000000 | RPM | required | The highest speed. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 500.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 15.0 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[]: particle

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

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds: sound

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

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot: pilot sound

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

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Timing: Timing

The times to start, to stop and to change speed.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| SpoolUp | number 0.01..60 | SECONDS | 3.0 | The time to go from idle to full power. |
| SpoolDown | number 0.01..60 | SECONDS | 2.0 | The time to go from full power to idle. |
| StartDuration | number 0..60 | SECONDS | 0.0 | How long a start takes. The engine gives no power until it ends. 0 starts immediately. |
| StopDuration | number 0..60 | SECONDS | 0.0 | How long a stop takes. The player cannot start the engine until it ends. 0 stops immediately. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet]: turbojet engine

A jet engine. It pushes the craft without a propeller.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Thrust | number 1..10000000 | NEWTONS | required | The full thrust when the craft does not move. |
| Drive | block Drive | NONE | required | The highest speed and the fuel. |
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | {} | The times to start, to stop and to change speed. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Drive: Drive

The highest speed and the fuel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Revs | block Revs | NONE | required | The speeds of the engine. |
| Store | string | NONE | required | The id of the fuel tank in Stores. |
| IdleFraction | number 0..1 | NONE | 0.5 | The thrust and the speed at idle, as a part of the full values. |
| Consumption | number 0.1..200 | GRAMS_PER_KN_S | 25.0 | How much fuel the engine burns for its thrust. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Drive.Revs: Revs

The speeds of the engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Max | number 1..1000000 | RPM | required | The highest speed. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 700.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 10.0 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[]: particle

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

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds: sound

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

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot: pilot sound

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

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Motion.Propulsion.Units[].Engine[Type=turbojet].Timing: Timing

The times to start, to stop and to change speed.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| SpoolUp | number 0.01..60 | SECONDS | 4.0 | The time to go from idle to full power. |
| SpoolDown | number 0.01..60 | SECONDS | 2.0 | The time to go from full power to idle. |
| StartDuration | number 0..60 | SECONDS | 0.0 | How long a start takes. The engine gives no power until it ends. 0 starts immediately. |
| StopDuration | number 0..60 | SECONDS | 0.0 | How long a stop takes. The player cannot start the engine until it ends. 0 stops immediately. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket]: rocket engine

A rocket motor. The player cannot stop it after its start.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Effects | block Effects | NONE | {} | The heat, the exhaust and the sounds. |
| Timing | block Timing | NONE | required | How the motor burns. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects: Effects

The heat, the exhaust and the sounds of the engine while it runs.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Heat | number -273..10000 | CELSIUS | 1500.0 | The temperature of the engine while it runs. |
| HeatTime | number 0.01..1000 | SECONDS | 0.5 | The time in which the engine becomes this hot. |
| Exhaust | block Exhaust | NONE | absent | The particles and the light at the exhaust. |
| Sounds | block Sounds | NONE | absent | The sounds of the engine. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust: Exhaust

The particles and the light at the exhaust of an engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | required | The bone of the exhaust. |
| Particles | list of block particle | NONE | [] | The particles of the exhaust. |
| From | string | NONE | absent | The id of a cue whose particles replace Particles. |
| Emission | block Emission | NONE | absent | The light and the heat of the exhaust. |
| EmissionLength | number 0..100 | BLOCKS | absent | How far the exhaust goes behind the bone. If the key is absent and Emission is there, it is 3. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[]: particle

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

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds: sound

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

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot: pilot sound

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

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Layers[]: sound layer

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

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Layers[].SpeedBand: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Layers[].Load: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Layers[].Zone: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Layers[].Speed: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Layers[].Slip: fade window

A range in which something plays. It is silent outside, and it becomes loud and silent slowly at the ends.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FadeInStart | number | NONE | required | The value where the sound starts to become loud. |
| FadeInEnd | number | NONE | required | The value where the sound is fully loud. |
| FadeOutStart | number | NONE | required | The value where the sound starts to become silent. |
| FadeOutEnd | number | NONE | required | The value where the sound is silent. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Heat: sound heat

Makes a shot louder, brighter and higher when a variable rises, for example the heat of the barrel.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Level | block Heat level | NONE | required | The variable and its range. |
| Gain | number 0.0..12.0 | DECIBELS | 0.0 | How much louder the shot is at the end of the range. |
| Brightness | number 0.0..18.0 | DECIBELS | 0.0 | How much stronger the middle and high tones are at the end of the range. |
| Pitch | number -0.5..0.5 | NONE | 0.0 | How much the pitch changes at the end of the range, as a part of the pitch. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Heat.Level: Heat level

The variable of the mount that changes the sound of a shot.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| By | non-empty string | NONE | required | The number variable to follow. |
| Start | number | NONE | 0.0 | The value of the variable at which the change starts. |
| End | number | NONE | 1.0 | The value of the variable at which the change is full. |
| Curve | list of [x, y] points | NONE | absent | Points [x, y] that change the strength. x goes up from 0 to 1, and y is 0 or more. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Timing: Timing

How a rocket motor burns.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Phases | list of block Phase | NONE | required | The phases of the burn, in order. |

## $.Motion.Propulsion.Units[].Engine[Type=rocket].Timing.Phases[]: Phase

One phase of the burn.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Duration | number 0..3600 | SECONDS | required | How long the phase lasts. |
| Thrust | number -100000000..100000000 | NEWTONS | required | The thrust in this phase. |

## $.Motion.Propulsion.Units[].Gearbox: gearbox

The gears between the engine and the drives.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Ratios | list of number | NONE | [1.0] | The ratios of the forward gears, first gear first. |
| Reverse | number | NONE | absent | The ratio of reverse. If the key is absent, there is no reverse gear. |
| FinalDrive | number 0.001..1000 | NONE | 1.0 | The ratio after the gearbox. It multiplies all gears. |
| UpShift | list of number | RPM | absent | The engine speed at which each gear changes up. If the key is absent, it comes from the engine. |
| DownShift | list of number | RPM | absent | The engine speed at which each gear changes down. If the key is absent, it comes from the engine. |
| ShiftTime | number 0..10 | SECONDS | 0.0 | How long a gear change takes. |
| Efficiency | number 0.1..1 | NONE | absent | The part of the power that comes to the drives. |
| KickDown | number 0..1 | NONE | absent | The throttle at which the gearbox changes down for more force. |
| Converter | block Converter | NONE | absent | A torque converter between the engine and the gearbox. |
| LowRange | block LowRange | NONE | absent | The low gears of an all-wheel-drive vehicle. |
| Gate | block gate or a "From" preset | NONE | absent | The positions of the gear lever. They only move the picture of the lever. |

## $.Motion.Propulsion.Units[].Gearbox.Converter: Converter

A torque converter between the engine and the gearbox.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| StallRatio | number 1..10 | NONE | required | Multiplies the torque of the engine when the craft does not move. |
| CouplingRatio | number 0.05..1 | NONE | 0.85 | At this part of the engine speed, the converter stops multiplying the torque. |

## $.Motion.Propulsion.Units[].Gearbox.LowRange: LowRange

The low gears of an all-wheel-drive vehicle, for slow movement with much force.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Ratio | number 1..10 | NONE | required | Multiplies the torque in low range. |
| EngageSpeed | number 0..50 | BLOCKS_PER_SECOND | 1.0 | Low range starts only below this speed and in first gear. |
| EngageTime | number 0..60 | SECONDS | 0.5 | How long the player must hold the throttle at KickDown before low range starts. |

## $.Motion.Propulsion.Units[].Gearbox.Gate: gate

The positions of the gear lever as [side, fore]. Side -1 is left for the driver, fore 1 is forward, and fore 0 is the neutral row.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | string | NONE | absent | The preset to start from, a file in presets/gates. The other keys here replace its keys. |
| Slots | map of list of number | NONE | required | The position for each gear: R reverse, N neutral (necessary), 1 and higher forward gears, D all forward gears without a position. |

## $.Motion.Propulsion.Units[].Drives[][Type=propeller]: propeller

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

## $.Motion.Propulsion.Units[].Drives[][Type=propeller].Collective: Collective

The range of the blade angle of a rotor.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Min | number -90..90 | DEGREES | required | The blade angle at the lowest position of the lever. |
| Max | number -90..90 | DEGREES | required | The blade angle at the highest position of the lever. |

## $.Motion.Propulsion.Units[].Drives[][Type=nozzle]: nozzle

The nozzle of a rocket or a jet engine.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | absent | The bone that gives the push. Without At, the push is at the centre of its collision boxes, or at its pivot. |
| At | vector [x,y,z] in model px | PIXELS | absent | The point of the push. |
| Axis | vector [x,y,z] | NONE | required | The direction of the push along the axes of the model. |
| Vector | number 0..45 | DEGREES | 0.0 | How far the nozzle turns the thrust. |

## $.Motion.Propulsion.Units[].Drives[][Type=track]: track

A trackthat the engine turns through a drive of Drive.Gear.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | absent | The bone that gives the push. Without At, the push is at the centre of its collision boxes, or at its pivot. |
| At | vector [x,y,z] in model px | PIXELS | absent | The point of the push. |
| Axis | vector [x,y,z] | NONE | required | The direction of the push along the axes of the model. |
| Drive | string | NONE | required | The id of the drive in Drive.Gear. |

## $.Motion.Propulsion.Units[].Drives[][Type=wheel]: wheel

A wheelthat the engine turns through a drive of Drive.Gear.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | absent | The bone that gives the push. Without At, the push is at the centre of its collision boxes, or at its pivot. |
| At | vector [x,y,z] in model px | PIXELS | absent | The point of the push. |
| Axis | vector [x,y,z] | NONE | required | The direction of the push along the axes of the model. |
| Drive | string | NONE | required | The id of the drive in Drive.Gear. |

## $.Motion.Propulsion.Units[].Drives[][Type=water]: water

A water jet. It pushes only while its point is in a liquid.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bone | model bone | NONE | absent | The bone that gives the push. Without At, the push is at the centre of its collision boxes, or at its pivot. |
| At | vector [x,y,z] in model px | PIXELS | absent | The point of the push. |
| Axis | vector [x,y,z] | NONE | required | The direction of the push along the axes of the model. |
| Thrust | number 0..1000000000 | NEWTONS | required | The thrust at full throttle. |
| Steer | block Steer | NONE | {"Angle":0.0} | How far the jet turns with the steering of the player. |

## $.Motion.Propulsion.Units[].Drives[][Type=water].Steer: Steer

How far the water jet turns.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Angle | number 0..90 | DEGREES | required | The largest angle to each side. |

## $.Motion.Propulsion.Units[].Ignition: ignition

When the engine can run. Write one of the keys When and Delay.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| When | condition | NONE | absent | The engine can run only while this condition is true. It reads the variables of the craft. |
| Delay | number 0..30 | SECONDS | absent | The time from the launch to the start of the engine. |

## $.Motion.Propulsion.Units[].Module: module

Makes the engine a part that takes damage. A damaged engine has less power.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Group | string | NONE | required | The id of the group in Body.Collision. The group must have only one bone. |
| Health | integer | NONE | required | The health of the engine. |
| Twins | list of string | NONE | [] | The groups of more engines on the same shaft, for example the second engine of a helicopter. Each engine has its own Health and gives an equal part of the power. |

## $.Motion.Drop: drop

How a round falls after its release.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Mass | number 0.01..100.0 | KG | 0.25 | The mass of the round in the fall. |
| DragCoefficient | number 0.01..4.0 | NONE | 0.55 | The drag coefficient of the round. |
| CrossSection | number 1.0E-4..5.0 | SQUARE_METRES | 0.0013 | The area of the round from the front, in square metres. |
| AlignStiffness | number 0.0..50.0 | NONE | 0.9 | How strongly the air turns the nose of the round into the direction of flight. |
| AngularDamping | number 0.0..50.0 | PER_SECOND | 2.2 | How quickly the air stops the turn of the round. |
| Yaw | number | DEGREES | 180.0 | The angle that turns the model around the direction of flight, if the model does not point forward. |
| Flutter | number 0.0..30.0 | DEGREES | 4.0 | The largest angle to which the nose of the model moves in the fall. 0 has no effect. |
| AxialRoll | boolean | NONE | true | If true, the model turns around its nose in the fall. If false, its fins stay level. |
| WindScale | number 0.0..2.0 | NONE | 1.0 | How much of the wind moves the round. 1 is the real wind. 0 is no wind. |
| RollRate | number 0..3600 | DEGREES_PER_SECOND | 206.26480624709635 | How fast the model turns around its nose. AxialRoll must be true. |

## $.Motion.Deflect: deflect

How a player can hit a falling round away.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Enabled | boolean | NONE | true | If true, a player can hit the round away. |
| Restitution | number 0.0..1.0 | NONE | 0.45 | The share of its speed with which the round goes back. |
| MaxImpulse | number 0.0..5.0 | NONE | 0.08 | The largest push of the hit, in kilogram-blocks for each tick. |
| RequiredTool | string | NONE | "" | The id of the item that the player must hold. If it is empty, all items and an empty hand are permitted. |
| DeflectDelay | number 0..5, rounded to a tick (1/20) | SECONDS | 0.2 | How long after the hit the round cannot explode at the player who hit it. |

## $.Motion.Grenade: grenade

A round that bounces and rolls and does not explode on contact.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Restitution | number 0.0..1.0 | NONE | 0.35 | The share of its speed that the round keeps after it bounces off a block. |
| MinBounceSpeed | number 0..40 | BLOCKS_PER_SECOND | 1.2 | The speed below which the round does not bounce. |
| GroundFriction | number 0.0..1.0 | NONE | 0.78 | The share of its speed that a rolling round keeps in each tick. |
| EntityRestitution | number 0.0..1.0 | NONE | 0.25 | The share of its speed that the round keeps after it bounces off an entity. |

## $.Motion.HangSwing: hang swing

How a round swings below its mount before the release.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Enabled | boolean | NONE | true | If true, the round swings. If false, it does not. |
| PivotY | number -16.0..16.0 | PIXELS | 2.75 | The height of the point on the model at which the round hangs. |
| MaxLean | number 0.0..90.0 | DEGREES | 38.0 | The largest angle of the swing. |
| DragGain | number 0.0..1000.0 | NONE | 30.0 | How much the airspeed pushes the round to the rear. |
| FollowYaw | boolean | NONE | true | If true, the round turns with the heading of the craft. |
| Hz | number 0.1..20.0 | PER_SECOND | 1.2 | How quickly the round swings back. |
| DampingRatio | number 0.0..1.0 | NONE | 0.4 | How quickly the swing stops. With 0 it does not stop, and with 1 the round goes back only one time. |

## $.Motion.Launch: launch

How a tube or a gun fires the round.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| MuzzleVelocity | number 0..2000 | BLOCKS_PER_SECOND | 60.0 | The speed that the round gets in the direction of the tube. |
| Dispersion | number 0.0..45.0 | DEGREES | 0.0 | The largest random angle between the tube and the start direction of the round. |
| MuzzleVelocitySpread | number 0.0..1.0 | NONE | 0.0 | The largest random share of MuzzleVelocity that is added to it or taken from it. |
| EnergyScale | number 0.0..4.0 | NONE | 1.0 | The share of the launch energy of the mount that the round gets. |
| Pellets | block pellets | NONE | {} | The number of rounds that one shot releases. |

## $.Motion.Launch.Pellets: pellets

The number of rounds that one shot releases, and how far they spread.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Count | integer 1..32 | NONE | 1 | The number of rounds for one shot. |
| Cone | number 0.0..45.0 | DEGREES | 0.0 | The largest random angle of each round from the direction of the shot. |

## $.Motion.Guidance: guidance

How a round steers.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Type | registered guidance law | NONE | required | command: the round follows the sight of the operator. homing: the round follows its target. |
| Settings | object | NONE | absent | The settings of a behaviour of an add-on. The mod of the behaviour declares the keys. This key is permitted only beside the id of an add-on, for example mymod:nova. |
| MaxLateralLoad | number 0..60 | NONE | 10.0 | The largest load of a turn, in g. It includes the 1 g against gravity. |
| Coast | number 0..30, rounded to a tick (1/20) | SECONDS | 1.0 | How long the round flies straight after it loses its commands. After that, it falls. |
| MaxRange | number 0..20000 | BLOCKS | 6000.0 | The range of the link for command. The range of the seeker for homing. |
| Response | number 0.05..10 | SECONDS | 0.25 | How quickly the round goes back to the line of sight. A lower value is quicker. Only for command. |
| Loft | number 0..50 | BLOCKS | 1.5 | The height of the round above the line of sight at the launch. Only for command. |
| LoftFade | number 1..20000 | BLOCKS | 300.0 | The distance in which Loft decreases to zero. Only for command. |
| Uplink | block guidance uplink | NONE | absent | The radio link that sends the commands. If it is absent, no jammer can stop them. Only for command. |
| Navigation | number 0..10 | NONE | 4.0 | How strongly the round turns to meet its target. Only for homing. |
| SeekerHalfAngle | number 0..90 | DEGREES | 30.0 | The largest angle from the tube at which the seeker finds a target. Only for homing. |
| Gimbal | number 0..90 | DEGREES | 45.0 | The largest angle from the nose at which the seeker sees its target in flight. Only for homing. |
| MaxSightRate | number 0..360 | NONE | 30.0 | The quickest movement of a target that the seeker can follow, in degrees per second. Only for homing. |
| Lock | number 0..10, rounded to a tick (1/20) | SECONDS | 1.0 | How long the operator must aim at one target before the lock. Only for homing. |
| MinHeat | number -50..3000 | CELSIUS | 50.0 | The temperature of the coldest target that the seeker sees. Only for homing. |
| LoseChance | number 0..1 | NONE | 0.0 | The probability that the seeker loses its target. Only for homing. |
| LoseWithin | number 0..60 | SECONDS | 2.0 | The latest time after the launch at which the seeker can lose its target. Only for homing. |
| Target | lock or view | NONE | "lock" | lock: the target is the one that the launcher locked. view: the target is the point on the blocks at which the sight aims. Only for homing. |
| Delay | number 0..30 | SECONDS | 0.0 | The time after the launch in which the round does not steer. |
| Fins | block guidance fins | NONE | absent | How the speed of the round limits its turns. If it is absent, the speed has no effect. |

## $.Motion.Guidance.Uplink: guidance uplink

The radio link that sends the commands. A jammer can stop it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Channel | integer 1..8 | NONE | 1 | The channel of the radio link. |
| MinSignal | number 0..1 | NONE | 0.01 | The link stops when a jammer decreases its signal to this value. |

## $.Motion.Guidance.Fins: guidance fins

How the speed of the round limits its turns.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| FullAuthoritySpeed | number 1..1000 | BLOCKS_PER_SECOND | required | The speed above which the round can use the full MaxLateralLoad. |
| LiftToDrag | number 0.5..50 | NONE | required | The ratio of lift to drag. A lower value makes the round slower in a turn. |

## $.World: projectile world

How long the round stays in the world, and how far away players see it.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Lifetime | number 0.05..600, rounded to a tick (1/20) | SECONDS | absent | The time after which the round is gone. If it is absent, it is 30 seconds. |
| TrackingRange | integer 8..4096 | BLOCKS | absent | The distance at which players see the round. If it is absent, the setting of the mod applies. |
| ChunkRadius | integer 0..8 | CHUNKS | absent | The number of chunks around the round that stay active. If it is absent, it is 0. |
| Far | block far policy | NONE | absent | What the round does when it flies far from all players. |
| CrossSection | number 1.0E-5..10000 | SQUARE_METRES | absent | The radar cross-section, in square metres. If it is absent, the size of the round gives it. |
| Object | object id or a block with From | NONE | absent | The object that a player puts on the ground with the item of the round, for example a mine. If it is absent, the item puts down no object. |

## $.World.Far: far policy

What the craft does when it flies far from all players.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Enabled | boolean | NONE | true | If true, the craft can fly on without loaded chunks. If false, it keeps the chunks near it loaded. |
| Margin | integer 0..32 | CHUNKS | 2 | How far past the view distance of the players the craft still uses loaded chunks. |
| Land | boolean | NONE | absent | If true, a craft that lands far away loads the chunks there and stays in the world. If it is absent, only a round without a warhead does not. |

## $.Effects: projectile effects

The sounds, the particles and the look of the round.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Cues | list of cue rows | NONE | [] | The sounds and the particles of the launch, the start of the engine, the impact, the ricochet and the explosion. |
| ImpactScale | number 0.25..8 in quarter steps | NONE | absent | How much larger the particles of an impact and a ricochet are. The value must be a multiple of 0.25. |
| Impact | number 0..60, rounded to a tick (1/20) | SECONDS | absent | How long the particles of an impact continue. If it is absent, they occur one time. |
| FadeOut | number 0..600, rounded to a tick (1/20) | SECONDS | absent | The time at the end of the life in which the round becomes smaller and transparent. If it is absent, there is none. |
| ShadowRadius | number 0.0..8.0 | BLOCKS | absent | The radius of the shadow on the ground. If it is absent, it is 0.2. |
| Tracer | block tracer | NONE | absent | The tracer of the round. If it is absent, there is none. |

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

## $.Effects.Tracer: tracer

A line of light behind the round in flight.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Color | RGB hex or [r,g,b] | NONE | "#ffdd66" | The colour in daylight. |
| NightColor | RGB hex or [r,g,b] | NONE | "#33ff33" | The colour in the dark. |
| Width | number 0.001..2.0 | BLOCKS | 0.03 | The width of the bright core. |
| Halo | number 0.0..20.0 | BLOCKS | 0.15 | The radius of the glow around the core. |
| HaloAlpha | number 0.0..1.0 | NONE | 0.9 | The opacity of the glow. |
| CoreWhiten | number 0.0..1.0 | NONE | 0.85 | How white the core is. 0 uses the colour, and 1 is white. |
| MinCore | number 0.0..64.0 | PIXELS | 3.0 | The smallest radius of the core on the screen. |
| MinHalo | number 0.0..256.0 | PIXELS | 10.0 | The smallest radius of the glow on the screen. |
| DayAlpha | number 0.0..1.0 | NONE | 1.0 | The brightness of the core in full daylight. |
| HaloDayAlpha | number 0.0..1.0 | NONE | absent | The brightness of the glow in full daylight. If it is absent, DayAlpha applies. |
| Near | number 0.0..256.0 | BLOCKS | 0.0 | The distance from the camera below which Width and Halo become smaller. 0 has no effect. |
| NearScale | number 0.0..1.0 | NONE | 1.0 | The factor for Width and Halo very near the camera. 1 has no effect. |
| Ignite | number 0.0..1000.0 | BLOCKS | 0.0 | The distance that the round flies before the tracer starts to burn. |
| FadeIn | number 0.0..1000.0 | BLOCKS | 0.0 | The distance in which the tracer reaches its full brightness. |
| Exposure | number 0.0..5.0 | SECONDS | 0.05 | The length of the line as a time of flight. When the round stops, the line becomes shorter in the same time. |
| Burn | number 0.0..60.0 | SECONDS | 3.0 | How long the tracer burns after the shot. |
| ViewDistance | number 0..100000 | BLOCKS | 1500.0 | The distance at which a player who does not see the round still sees its tracer. |
| Emission | block emission | NONE | absent | The light and the heat that the tracer gives. |
| Texture | string | NONE | absent | The texture of the glow. If it is absent, there is no glow. |

## Removed keys

- $.DisplayName: use General.Name
- $.Usage: use General.Usage
- $.RoundsPerItem: use General.RoundsPerItem
- $.WeightGrams: use Body.Mass
- $.Collision: use Body.Collision
- $.PartHealth: use Body.PartHealth
- $.CrushN: use Body.Crush
- $.Texture: use Model.Texture
- $.Stats: use Rules.Stats
- $.Warhead: use Rules.Warhead
- $.Fuze: use Rules.Fuze
- $.Kinetic: use Rules.Kinetic
- $.PenetrationMm: use Rules.PenetrationDepth
- $.Penetration: use Rules.Penetration
- $.Ricochet: use Rules.Ricochet
- $.Blow: use Rules.Blow
- $.ArmorClass: use Rules.ArmorClass
- $.Propulsion: use Motion.Propulsion
- $.Drop: use Motion.Drop
- $.Deflect: use Motion.Deflect
- $.Grenade: use Motion.Grenade
- $.HangSwing: use Motion.HangSwing
- $.Launch: use Motion.Launch
- $.Guidance: use Motion.Guidance
- $.Lifetime: use World.Lifetime
- $.TrackingRange: use World.TrackingRange
- $.ChunkRadius: use World.ChunkRadius
- $.Far: use World.Far
- $.RcsM2: use World.CrossSection
- $.Cues: use Effects.Cues
- $.ImpactScale: use Effects.ImpactScale
- $.ImpactTicks: use Effects.Impact
- $.FadeOut: use Effects.FadeOut
- $.ShadowRadius: use Effects.ShadowRadius
- $.Tracer: use Effects.Tracer
- $.Behavior: use Type
- $.Stream: use World.ChunkRadius
- $.Signature: use Motion.Propulsion.Units[].Engine.Effects.Heat
- $.Motor: use a Motion.Propulsion block with a rocket engine
- $.Sounds: use Effects.Cues: [{"On": "detonate", "Sound": {...}}]
- $.LaunchSounds: use Effects.Cues: [{"On": "launch", "Sound": {...}}]
- $.particles: use Effects.Cues: [{"On": "detonate", "Particles": [...]}]
- $.particlesFrom: use Effects.Cues: [{"On": "detonate", "From": "<cue id>"}]
- $.Casing: use the mount's Eject: {"Round": "<case round>"}
- $.Model.Layers[].Mount: use Model.Layers of the round
- $.Body.Collision.BoneMass: use Groups[]: Mass, CenterOfMass, Friction
- $.Body.Collision.PartHp: use Groups[]: Health
- $.Body.Collision.WeatherCover: use Groups[]: Cover, SplashSpeed
- $.Body.Collision.KeyedBones: use Groups[]: Keyed
- $.Body.Collision.ArmorRicochetDeg: use Ricochet of an armour class, and write "Armor": "<id>".
- $.Body.Collision.ArmorOvermatch: delete this key. A round of the class of the part, or of a higher class, damages the part.
- $.Body.Collision.ArmorCladding: give each cover bone's group its class: "Armor": "<armor class id>".
- $.Body.PartHealth.Hp: use Health
- $.Rules.PenetrationMm: use PenetrationDepth
- $.Rules.Warhead.Blast.ChargeKg: use ChargeMass
- $.Rules.Warhead.Fragmentation.HalfAngleDeg: use HalfAngle
- $.Rules.Warhead.Fragmentation.ReachM: use Reach
- $.Rules.Warhead.Fragmentation.SpeedLossPerM: use SpeedLoss
- $.Rules.Warhead.Fragmentation.PenetrationMm: use PenetrationDepth
- $.Rules.Warhead.Fragmentation.MassG: use Mass, kg
- $.Rules.Warhead.Fragmentation.SpeedMs: use Speed
- $.Rules.Warhead.Thermobaric.ChargeKg: use ChargeMass
- $.Rules.Warhead.Incendiary.BurnSeconds: use Burn
- $.Rules.Fuze.ArmingDelaySeconds: use ArmingDelay
- $.Rules.Fuze.Timer.FuseTicks: use Fuse
- $.Rules.Fuze.Airburst.TimeErrorMs: use TimeError
- $.Rules.Fuze.Airburst.ProgrammedDistance: delete this key, because the fire control sets the time of the airburst fuze
- $.Rules.Fuze.Airburst.ExternallyOverridable: delete this key, because the fire control sets the time of the airburst fuze
- $.Rules.Kinetic.DamagePerKJ: use DamageRate
- $.Rules.Ricochet.GroundDeg: use Ground
- $.Rules.Ricochet.ScatterDeg: use Scatter
- $.Rules.Ricochet.TracerOutSeconds: use TracerOut
- $.Motion.Propulsion.Stores[].Kind: use Resource
- $.Motion.Propulsion.Stores[].CapacityMah: use Capacity
- $.Motion.Propulsion.Stores[].Liters: use Volume
- $.Motion.Propulsion.Units[].Engine[Type=electric].Kind: use Type
- $.Motion.Propulsion.Units[].Engine[Type=electric].Id: use From
- $.Motion.Propulsion.Units[].Engine[Type=electric].Power: use Drive.Power
- $.Motion.Propulsion.Units[].Engine[Type=electric].Revs: use Drive.Revs
- $.Motion.Propulsion.Units[].Engine[Type=electric].Inertia: use Drive.Inertia
- $.Motion.Propulsion.Units[].Engine[Type=electric].Reversible: use Drive.Reversible
- $.Motion.Propulsion.Units[].Engine[Type=electric].Store: use Drive.Store
- $.Motion.Propulsion.Units[].Engine[Type=electric].SpeedConstant: use Drive.SpeedConstant
- $.Motion.Propulsion.Units[].Engine[Type=electric].Resistance: use Electric.Resistance, now in milliohms
- $.Motion.Propulsion.Units[].Engine[Type=electric].NoLoadCurrent: use Electric.NoLoadCurrent
- $.Motion.Propulsion.Units[].Engine[Type=electric].MaxCurrent: use Electric.MaxCurrent
- $.Motion.Propulsion.Units[].Engine[Type=electric].EscEfficiency: use Electric.ControllerEfficiency
- $.Motion.Propulsion.Units[].Engine[Type=electric].HeatC: use Effects.Heat
- $.Motion.Propulsion.Units[].Engine[Type=electric].HeatTime: use Effects.HeatTime
- $.Motion.Propulsion.Units[].Engine[Type=electric].Sounds: use Effects.Sounds
- $.Motion.Propulsion.Units[].Engine[Type=electric].Exhaust: use Effects.Exhaust
- $.Motion.Propulsion.Units[].Engine[Type=electric].StartTime: use Timing.StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=electric].StopTime: use Timing.StopDuration
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].Distance: use Spacing
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].IsBright: use Bright
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].IsBlended: use Blended
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].Pos: use Position
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].Rot: use Rotation
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Mode: use Mix
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Heat.GainDb: use Gain
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Heat.BrightDb: use Brightness
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Heat.Level.From: use Start
- $.Motion.Propulsion.Units[].Engine[Type=electric].Effects.Sounds.Heat.Level.To: use End
- $.Motion.Propulsion.Units[].Engine[Type=piston].Kind: use Type
- $.Motion.Propulsion.Units[].Engine[Type=piston].Id: use From
- $.Motion.Propulsion.Units[].Engine[Type=piston].Power: use Drive.Power
- $.Motion.Propulsion.Units[].Engine[Type=piston].Revs: use Drive.Revs
- $.Motion.Propulsion.Units[].Engine[Type=piston].Inertia: use Drive.Inertia
- $.Motion.Propulsion.Units[].Engine[Type=piston].Store: use Drive.Store
- $.Motion.Propulsion.Units[].Engine[Type=piston].Consumption: use Drive.Consumption
- $.Motion.Propulsion.Units[].Engine[Type=piston].Friction: use Drive.Friction
- $.Motion.Propulsion.Units[].Engine[Type=piston].HeatC: use Effects.Heat
- $.Motion.Propulsion.Units[].Engine[Type=piston].HeatTime: use Effects.HeatTime
- $.Motion.Propulsion.Units[].Engine[Type=piston].Sounds: use Effects.Sounds
- $.Motion.Propulsion.Units[].Engine[Type=piston].Exhaust: use Effects.Exhaust
- $.Motion.Propulsion.Units[].Engine[Type=piston].StartTime: use Timing.StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=piston].StopTime: use Timing.StopDuration
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].Distance: use Spacing
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].IsBright: use Bright
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].IsBlended: use Blended
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].Pos: use Position
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].Rot: use Rotation
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Mode: use Mix
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Heat.GainDb: use Gain
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Heat.BrightDb: use Brightness
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Heat.Level.From: use Start
- $.Motion.Propulsion.Units[].Engine[Type=piston].Effects.Sounds.Heat.Level.To: use End
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Kind: use Type
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Id: use From
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Power: use Drive.Power
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Revs: use Drive.Revs
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Inertia: use Drive.Inertia
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Store: use Drive.Store
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Consumption: use Drive.Consumption
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Friction: use Drive.Friction
- $.Motion.Propulsion.Units[].Engine[Type=diesel].HeatC: use Effects.Heat
- $.Motion.Propulsion.Units[].Engine[Type=diesel].HeatTime: use Effects.HeatTime
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Sounds: use Effects.Sounds
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Exhaust: use Effects.Exhaust
- $.Motion.Propulsion.Units[].Engine[Type=diesel].StartTime: use Timing.StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=diesel].StopTime: use Timing.StopDuration
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].Distance: use Spacing
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].IsBright: use Bright
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].IsBlended: use Blended
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].Pos: use Position
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].Rot: use Rotation
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Mode: use Mix
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Heat.GainDb: use Gain
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Heat.BrightDb: use Brightness
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Heat.Level.From: use Start
- $.Motion.Propulsion.Units[].Engine[Type=diesel].Effects.Sounds.Heat.Level.To: use End
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Kind: use Type
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Id: use From
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Power: use Drive.Power
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Revs: use Drive.Revs
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Store: use Drive.Store
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].IdleGas: use Drive.IdleGas
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Consumption: use Drive.Consumption
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].HeatC: use Effects.Heat
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].HeatTime: use Effects.HeatTime
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Sounds: use Effects.Sounds
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Exhaust: use Effects.Exhaust
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].SpoolUp: use Timing.SpoolUp
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].SpoolDown: use Timing.SpoolDown
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].StartTime: use Timing.StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].StopTime: use Timing.StopDuration
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].Distance: use Spacing
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].IsBright: use Bright
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].IsBlended: use Blended
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].Pos: use Position
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].Rot: use Rotation
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Mode: use Mix
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Heat.GainDb: use Gain
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Heat.BrightDb: use Brightness
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Heat.Level.From: use Start
- $.Motion.Propulsion.Units[].Engine[Type=turboshaft].Effects.Sounds.Heat.Level.To: use End
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Kind: use Type
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Id: use From
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Revs: use Drive.Revs
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Store: use Drive.Store
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].IdleFraction: use Drive.IdleFraction
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Consumption: use Drive.Consumption
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].HeatC: use Effects.Heat
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].HeatTime: use Effects.HeatTime
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Sounds: use Effects.Sounds
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Exhaust: use Effects.Exhaust
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].SpoolUp: use Timing.SpoolUp
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].SpoolDown: use Timing.SpoolDown
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].StartTime: use Timing.StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].StopTime: use Timing.StopDuration
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].Distance: use Spacing
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].IsBright: use Bright
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].IsBlended: use Blended
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].Pos: use Position
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].Rot: use Rotation
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Mode: use Mix
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Heat.GainDb: use Gain
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Heat.BrightDb: use Brightness
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Heat.Level.From: use Start
- $.Motion.Propulsion.Units[].Engine[Type=turbojet].Effects.Sounds.Heat.Level.To: use End
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Kind: use Type
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Id: use From
- $.Motion.Propulsion.Units[].Engine[Type=rocket].HeatC: use Effects.Heat
- $.Motion.Propulsion.Units[].Engine[Type=rocket].HeatTime: use Effects.HeatTime
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Sounds: use Effects.Sounds
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Exhaust: use Effects.Exhaust
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Phases: use Timing.Phases
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.EmissionLengthM: use EmissionLength
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].Duration: use Lifetime, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].DurationRandomness: use LifetimeVariation, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].MovementDuration: use MotionDuration, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].FadeInTransparencyTime: use OpacityFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].FadeOutTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].FadeTransparencyTime: use OpacityFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].FadeInScaleTime: use ScaleFadeIn, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].FadeOutScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].FadeScaleTime: use ScaleFade, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].TextureDelays: use FrameIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].ColorDelays: use ColorIntervals, in seconds (ticks / 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].Distance: use Spacing
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].IsBright: use Bright
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].IsBlended: use Blended
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].Pos: use Position
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].Rot: use Rotation
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].RotationRandomness: use RotationVariation
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].RotationVelocity: use AngularSpeed, in degrees per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].InitialVelocity: use StartVelocity, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].SpreadRandomness: use VelocityVariation, in blocks per second (old value x 2)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].MovementVelocity: use Acceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].RelativeMovementVelocity: use RelativeAcceleration, in blocks per second squared (old value x 400)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].TerminalVelocity: use SpeedLimit, in blocks per second (old value x 20)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].RelativeInheritedVelocityFactor: use InheritedShare
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].ActiveAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].SpawningAnimations: use a cue with "When"/"While" (Cues)
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].SubParticles: not supported; list the particles in the cue
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].VelocityVector: use StartVelocity
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].SpreadFactorHorizontal: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].SpreadFactorVertical: use VelocityVariation
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].AxisAligned: use "RenderingOrientation": "fixed"
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].GroundSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].Model: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].Bounce: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].Friction: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Exhaust.Particles[].ContactSounds: use a round: a case is a round, thrown by the mount's "Eject"
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Mode: use Mix
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.StartTime: use StartDuration
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.MaxRange: use "Loudness" for the sound and "Until", "Zone" or "Curve" for a layer. The distances of a layer are parts of the reach of the sound. A Pilot sound has no reach.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.CrossFadeWidth: use "CrossFade", a part of the reach.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Loudness: delete this key. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Radius: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Voices: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.PitchSpread: write Radius, Voices and PitchSpread in the outer sound. Only the listener in the craft hears a Pilot sound.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Layers[].SoundId: use Sample
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Layers[].Rpm: use SpeedBand
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Layers[].Throttle: use Load with a range: "Load": {"FadeInStart", ...}.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Layers[].MaxRange: use "Until", a part of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Pilot.Layers[].Distance: use "Zone", in parts of the reach of the sound.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Heat.GainDb: use Gain
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Heat.BrightDb: use Brightness
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Heat.Level.Lag: delete this key. A shot reads the variable at the moment of the shot.
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Heat.Level.From: use Start
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Effects.Sounds.Heat.Level.To: use End
- $.Motion.Propulsion.Units[].Engine[Type=rocket].Timing.Phases[].Time: use Duration
- $.Motion.Propulsion.Units[].Gearbox.Id: use From
- $.Motion.Propulsion.Units[].Drives[][Type=propeller].Kind: use Type
- $.Motion.Propulsion.Units[].Drives[][Type=propeller].Id: use From
- $.Motion.Propulsion.Units[].Drives[][Type=propeller].Diameter: use RotorDiameter, in mm
- $.Motion.Propulsion.Units[].Drives[][Type=propeller].Pitch: use BladePitch, in mm
- $.Motion.Propulsion.Units[].Drives[][Type=propeller].MassGrams: use Mass, in kg
- $.Motion.Propulsion.Units[].Drives[][Type=propeller].CyclicDeg: use Cyclic
- $.Motion.Propulsion.Units[].Drives[][Type=nozzle].Kind: use Type
- $.Motion.Propulsion.Units[].Drives[][Type=nozzle].Id: use From
- $.Motion.Propulsion.Units[].Drives[][Type=nozzle].VectorDeg: use Vector
- $.Motion.Propulsion.Units[].Drives[][Type=track].Kind: use Type
- $.Motion.Propulsion.Units[].Drives[][Type=track].Id: use From
- $.Motion.Propulsion.Units[].Drives[][Type=track].RadiusM: delete this key. The radius comes from the drive's wheels.
- $.Motion.Propulsion.Units[].Drives[][Type=wheel].Kind: use Type
- $.Motion.Propulsion.Units[].Drives[][Type=wheel].Id: use From
- $.Motion.Propulsion.Units[].Drives[][Type=wheel].RadiusM: delete this key. The radius comes from the drive's wheels.
- $.Motion.Propulsion.Units[].Drives[][Type=water].Kind: use Type
- $.Motion.Propulsion.Units[].Drives[][Type=water].Id: use From
- $.Motion.Propulsion.Units[].Drives[][Type=water].ThrustN: use Thrust
- $.Motion.Propulsion.Units[].Drives[][Type=water].Steer.Deg: use Angle
- $.Motion.Propulsion.Units[].Ignition.Mechanism: write {"When": {"mech.<id>": "<state>"}}.
- $.Motion.Propulsion.Units[].Ignition.State: write {"When": {"mech.<id>": "<state>"}}.
- $.Motion.Propulsion.Units[].Module.Zone: use Group
- $.Motion.Propulsion.Units[].Module.Hp: use Health
- $.Motion.Drop.GravityScale: delete this key, because all rounds fall with real gravity
- $.Motion.Drop.ModelYawDeg: use Yaw
- $.Motion.Drop.FlutterDeg: use Flutter
- $.Motion.Deflect.ArmDelayAfterDeflect: use DeflectDelay
- $.Motion.HangSwing.MaxLeanDeg: use MaxLean
- $.Motion.HangSwing.Stiffness: use Hz
- $.Motion.HangSwing.Damping: use DampingRatio. With 0 the swing does not stop, and with 1 the round goes back only one time
- $.Motion.HangSwing.AccelGain: use Hz, because the acceleration of the craft always moves the round
- $.Motion.Launch.DispersionDeg: use Dispersion
- $.Motion.Launch.Pellets.ConeDeg: use Cone
- $.Motion.Guidance.Law: use Type
- $.Motion.Guidance.MaxLateralG: use MaxLateralLoad
- $.Motion.Guidance.CoastTicks: use Coast
- $.Motion.Guidance.MaxRangeM: use MaxRange
- $.Motion.Guidance.ResponseSeconds: use Response
- $.Motion.Guidance.LoftM: use Loft
- $.Motion.Guidance.LoftFadeM: use LoftFade
- $.Motion.Guidance.SeekerHalfAngleDeg: use SeekerHalfAngle
- $.Motion.Guidance.GimbalDeg: use Gimbal
- $.Motion.Guidance.MaxLosRateDegS: use MaxSightRate
- $.Motion.Guidance.LockTicks: use Lock
- $.Motion.Guidance.MinHeatC: use MinHeat
- $.Motion.Guidance.LoseWithinSeconds: use LoseWithin
- $.Motion.Guidance.DelaySeconds: use Delay
- $.Motion.Guidance.Fins.FullAuthorityMs: use FullAuthoritySpeed
- $.Effects.ImpactTicks: use Impact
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
- $.Effects.Tracer.WidthM: use Width
- $.Effects.Tracer.HaloM: use Halo
- $.Effects.Tracer.MinCorePx: use MinCore
- $.Effects.Tracer.MinHaloPx: use MinHalo
- $.Effects.Tracer.NearM: use Near
- $.Effects.Tracer.IgniteM: use Ignite
- $.Effects.Tracer.FadeInM: use FadeIn
- $.Effects.Tracer.ExposureSeconds: use Exposure
- $.Effects.Tracer.BurnSeconds: use Burn
