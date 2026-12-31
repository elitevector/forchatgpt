# batteries

## $: battery

A type of battery.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| General | block General | NONE | required | The name and the texts of the battery, and its item. |
| Cells | integer 1..8 | NONE | 6 | The number of cells in series. |
| Capacity | integer 300..8000 | MAH | 3300 | The capacity of the battery. |
| DischargeRating | integer 45..150 | NONE | 75 | The discharge rating (C) of the battery. |
| VoltagePerCell | number 1.0..5.0 | VOLTS | 3.7 | The nominal voltage of one cell. Cells multiplies it to give the voltage of the battery. |
| Mass | number 0..100 | KG | 0.47157 | The mass that the battery adds to the craft. |
| Model | block part model | NONE | required | The model of the battery and its texture. |
| Collision | block Collision | NONE | absent | The collision shape of the battery. If it is absent, Model.File gives the shape. |
| FullVoltagePerCell | number 1.0..10.0 | VOLTS | 4.2 | The voltage of a full cell. Propulsion.Stores uses it. |
| EmptyVoltagePerCell | number 1.0..10.0 | VOLTS | 3.3 | The voltage of an empty cell. Propulsion.Stores uses it. |
| ResistancePerCell | number 0.0..1000.0 | MILLIOHMS | 3.0 | The internal resistance of one cell. Propulsion.Stores uses it. |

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

## $.Collision: collision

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

## $.Collision.Groups[]: collision group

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

## Removed keys

- $.DisplayName: use General.Name
- $.CapacityMah: use Capacity
- $.CRating: use DischargeRating
- $.WeightGrams: use Mass, in kg
- $.Texture: use Model.Texture
- $.Model.Layers[].Mount: use Model.Layers of the round
- $.Collision.BoneMass: use Groups[]: Mass, CenterOfMass, Friction
- $.Collision.PartHp: use Groups[]: Health
- $.Collision.WeatherCover: use Groups[]: Cover, SplashSpeed
- $.Collision.KeyedBones: use Groups[]: Keyed
- $.Collision.ArmorRicochetDeg: use Ricochet of an armour class, and write "Armor": "<id>".
- $.Collision.ArmorOvermatch: delete this key. A round of the class of the part, or of a higher class, damages the part.
- $.Collision.ArmorCladding: give each cover bone's group its class: "Armor": "<armor class id>".
