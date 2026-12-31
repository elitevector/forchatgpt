# The MCS pack guide, version 1.0.0-beta.35

This file has all pages for pack authors. It is for MCS 1.0.0-beta.35.
The folder `pack-format` has all keys, and `example-pack` has the files of a full pack.

- [Make a pack for MCS](#make-a-pack-for-mcs)
- [Your first pack](#your-first-pack)
- [How to make a pack](#how-to-make-a-pack)
- [How to make a craft, a weapon or a mine](#how-to-make-a-craft-a-weapon-or-a-mine)
- [Wheeled vehicle](#wheeled-vehicle)
- [Tracked vehicle](#tracked-vehicle)
- [Multirotor drone](#multirotor-drone)
- [Fixed-wing drone](#fixed-wing-drone)
- [Helicopter](#helicopter)
- [Hand weapon](#hand-weapon)
- [Mine or charge](#mine-or-charge)
- [Names in a pack](#names-in-a-pack)
- [How to change a document of a different pack](#how-to-change-a-document-of-a-different-pack)
- [Ragdoll skeletons](#ragdoll-skeletons)
- [Blood and wounds](#blood-and-wounds)
- [Versions of the pack format](#versions-of-the-pack-format)

## Make a pack for MCS

These pages are for a person or an AI that makes a pack for the mod MCS (`mcs`).
A pack adds crafts, weapons, armour, sights, items and sounds.
You do not need Java or the source code.

### Which page for which task

| Task | Page |
|---|---|
| Make your first pack and load it | [first-pack.md](#your-first-pack) |
| Make a craft or a hand weapon | The walkthrough of its kind: [crafts/README.md](#how-to-make-a-craft-a-weapon-or-a-mine) |
| Make a hand weapon that fires a rocket | [A launcher](#a-launcher) |
| Make a mine, a charge, or a round that leaves mines | [crafts/mine.md](#mine-or-charge), [Mines and charges](#mines-and-charges) |
| Make a wheel or a door come off a vehicle in an explosion or a crash | [Parts that come off](#parts-that-come-off) |
| Hide a small thing until a player looks at it | [Visibility](#visibility) |
| Add a jammer or a mine detector to a craft | [A jammer on a craft](#a-jammer-on-a-craft), [Mine detector](#mine-detector) |
| Make armour, a sight, an item, a sound or an effect, or learn how the parts operate together | [PACK-AUTHORING-GUIDE.md](#how-to-make-a-pack) |
| Use a present battery, round, receiver or interface with a different model or different data | [Change a present part](#change-a-present-part) |
| Put tape, dirt, a mark, a bracket or a bag on a model | [Paints and layers](#paints-and-layers), [Decor](#decor) |
| Draw a page for a screen in the cockpit | [A page of a screen](#a-page-of-a-screen) |
| Make a wind, or set how a craft, a round or a particle feels it | [Winds](#winds) |
| Give the pack a picture, an animation or a link in the creative tab | [The section in the creative tab](#the-section-in-the-creative-tab) |
| Give a name to a bone, a seat, a zone, a mount or a file | [NAMES.md](#names-in-a-pack) |
| Change a document of a different pack | [patches.md](#how-to-change-a-document-of-a-different-pack) |
| Give a creature of a mod a body that falls (mod RagdollQuista) | [ragdoll-skeletons.md](#ragdoll-skeletons) |
| Set the wounds of a creature or of a round (mod BloodQuista) | [blood.md](#blood-and-wounds) |
| Find a key, its unit, its limits and its default | The reference: [pack-format](pack-format) |
| See what a new version adds, or move a pack to a new version | [VERSIONS.md](#versions-of-the-pack-format) |
| Make a behaviour that JSON cannot give | The Java API: Your first add-on |

### Order of work

1. Read [first-pack.md](#your-first-pack). Load its example. Now you know that your game and your files are correct.
2. Find the bundled craft or weapon that is nearest to yours. If a few values are different, make a variant with `From`.
   If only one part is different, change this part in your craft. Do not make a new battery, round or item for it.
3. If you need your own model, do the steps of the walkthrough of the kind.
4. Read the section of the guide for each part that the walkthrough does not have.
5. Load the game. Correct each error of the list.

### If you are an AI

First ask the person for the facts that you do not have:

- The version of MCS, the version of Minecraft and the loader.
- The kind of the thing, and the real object that it copies.
- The mass, the dimensions, the speed, the crew and the weapons.
- The models, the textures and the sounds that the person has, with the list of bones of each model.

Then obey these rules:

1. Write only a key that you found in `pack-format/keys.txt` or in the page of the document type. An unknown key stops the game.
2. Do not guess a unit. The reference gives the unit of each key.
3. Before you write the id of a sound, a cue, an engine or a round, find it in its pack. If you cannot see it, ask.
4. Take the names of bones from the model of the person. For a new model, take them from [NAMES.md](#names-in-a-pack).
5. Start from the example of a walkthrough or from a bundled document. Do not start from an empty file.
6. Tell the person which values are real, and which values you estimated.

Give the person these things:

- The tree of all files.
- Each JSON file in full. Do not write "the rest is the same".
- The bone tree of each model, with the pivots in pixels.
- The list of the textures and the sounds that the person must make.
- The steps to load the pack.

Do this check before you answer:

- [ ] The folder of each document is its type. The file name is its id, with a-z, 0-9 and `_`.
- [ ] Each key is in the reference, in the same block.
- [ ] Each required key is there.
- [ ] Each bone in the JSON is in the model. A wheel, a turret and a part with health are in the two models.
- [ ] Each id of a different pack has its prefix, and that pack is in `After` and in the two `.toml` files.
- [ ] The mass of a craft is the sum of its groups.
- [ ] A vehicle without a battery has `"RequiresPower": false`.

## Your first pack

You make a pack with two vehicles: a tank that is a variant of a bundled tank, and a buggy with its own model.
The full pack is the folder `example-pack`. The first line of each block is the place of the file in the pack.
A block can show only a part of its file. The text after `//` is a comment, and the game ignores it.

### 1. What you need

1. Install Forge for Minecraft 1.20.1, or NeoForge for Minecraft 1.21.1.
2. Put these mods in the folder `mods` of the game: MCS, MCSP, FPV Drones, SnAssets and SnAssets Particles.
   MCSP uses rounds of FPV Drones, so it needs that pack too.
3. Start the game one time without your pack.
4. Get a text editor. For a new model, get [Blockbench](https://www.blockbench.net).

### 2. Tell the game about your pack

Make an empty folder `demo`. The id of this pack is `demo`. If you change it, change it in each file and in each folder name.

```
demo
  mcs-pack.json
  pack.mcmeta
  META-INF/mods.toml                          Forge
  META-INF/neoforge.mods.toml                 NeoForge
  data/demo/platforms/training_tank.json      the tank
  data/demo/platforms/buggy.json              the buggy
  data/demo/engines/buggy.json                its engine
  data/demo/gearboxes/buggy.json              its gearbox
  assets/demo/bedrock/buggy.json              its drawn model
  assets/demo/bedrock/collision/buggy.json    its solid shape
  assets/demo/textures/entity/buggy.png       its texture
```

`mcs-pack.json` makes the mod a pack. `After` has each pack whose documents you use. `Tab` puts the items of the pack in the creative tab "MCS".

```json mcs-pack.json
{
  "Id": "demo",
  "Name": "Demo",
  "After": ["mcs", "mcsp"],
  "Tab": {}
}
```

```json pack.mcmeta
{
  "pack": { "description": "Demo", "pack_format": 15 }
}
```

The loader reads its own file. This is the file for Forge:

```toml META-INF/mods.toml
modLoader="lowcodefml"
loaderVersion="[47,)"
license="All Rights Reserved"

[[mods]]
modId="demo"
version="1.0.0"
displayName="Demo"
description="My first pack for MCS."

[[dependencies.demo]]
modId="mcs"
mandatory=true
versionRange="[1.0.0-beta.29,)"
ordering="AFTER"
side="BOTH"

[[dependencies.demo]]
modId="mcsp"
mandatory=true
versionRange="[0.1.0-beta.29,)"
ordering="AFTER"
side="BOTH"
```

This is the file for NeoForge:

```toml META-INF/neoforge.mods.toml
modLoader="lowcodefml"
loaderVersion="[4,)"
license="All Rights Reserved"

[[mods]]
modId="demo"
version="1.0.0"
displayName="Demo"
description="My first pack for MCS."

[[dependencies.demo]]
modId="mcs"
type="required"
versionRange="[1.0.0-beta.29,)"
ordering="AFTER"
side="BOTH"

[[dependencies.demo]]
modId="mcsp"
type="required"
versionRange="[0.1.0-beta.29,)"
ordering="AFTER"
side="BOTH"
```

`versionRange` is the oldest version with which the pack operates. The list of mods in the game shows the version of each mod.
`pack_format` is 15 in the bundled packs for all versions of Minecraft.

### 3. Make a variant

A variant needs no model and no texture. `From` copies a document of a bundled pack. You write only the keys that change.
`"Icon": {}` draws the model as the icon. Without it, the new item shows a placeholder.

```json data/demo/platforms/training_tank.json
{
  "From": "mcsp:leopard2a6",
  "General": { "Name": "Training Tank", "Order": 2, "Icon": {} },
  "Body": { "Hull": { "Health": 1000 } }
}
```

### 4. Load the pack

1. Put the content of the folder `demo` in a ZIP archive. `mcs-pack.json` must be in the root of the archive, not in a folder.
   With Python, this command in the folder `demo` does it:

       python -m zipfile -c ../demo-1.0.0.jar mcs-pack.json pack.mcmeta META-INF data assets

2. Give the archive the name `demo-1.0.0.jar`. If it is `demo-1.0.0.jar.zip`, remove `.zip`.
3. Put the file in the folder `mods`. Start the game.
4. Open the tab "MCS" in the creative inventory. Scroll down to the items of the pack. Take the tank. Right-click the top of a solid block.

If you load the pack before section 5, use `training_tank` as `Icon`. The item `buggy` does not exist before that section.

| What you see | What to do |
|---|---|
| The game stops, and the console has a list of errors | Correct each file and each key of the list. The crash report has the same list |
| The game starts, and the tab "MCS" does not have the items of the pack | `mcs-pack.json` is not in the root of the archive, or `Id` is not the `modId` |
| The craft has black and pink squares | The path of the texture is wrong. Look in the log for `MCS assets: missing` |
| A change has no effect | The game keeps the old file open. Stop the game, replace the `.jar`, and start the game |

### 5. Make your own craft

A craft is one document, a drawn model and a collision model. The engine and the gearbox are separate files, so crafts can share them.

#### The model

Make the model in Blockbench as a Bedrock model, and export it in the format 1.12.0. 16 pixels are 1 block. The front is -Z.
These are the bones of the buggy, with the pivots in pixels:

```
hull                 0, 0, 0
  steering_wheel     4.5, 17, -7      it turns with the front wheels
  camera             4.5, 28, 0       no cubes
  seat_front_right   4.5, 12, 4       no cubes: the hip of the driver
  seat_front_left    -4.5, 12, 4      no cubes: the hip of the passenger
  exit_right         26, 0, 4         no cubes: the feet of the driver after the exit
  exit_left          -26, 0, 4        no cubes
  wheel_left1        -14, 6, -13      the centre of the front left wheel
  wheel_right1       14, 6, -13
  wheel_left2        -14, 6, 13       the centre of the rear left wheel
  wheel_right2       14, 6, 13
```

`left` in a name is -X in the file, and `right` is +X. This is not the side of the driver.
The driver of a left-hand-drive car sits at +X, so this seat is `front_right`: [Rules for names](#rules).

An AI can write a simple model as text. Each cube has its lowest corner, its size and its place on the texture:

```json assets/demo/bedrock/buggy.json
{
  "format_version": "1.12.0",
  "minecraft:geometry": [{
    "description": { "identifier": "geometry.buggy", "texture_width": 128, "texture_height": 128 },
    "bones": [
      { "name": "hull", "pivot": [0, 0, 0], "cubes": [
        { "origin": [-9, 5, -20], "size": [18, 4, 40], "uv": [0, 0] },
        { "origin": [-9, 28, 9], "size": [18, 1, 1], "uv": [44, 58] }
      ] },
      { "name": "steering_wheel", "parent": "hull", "pivot": [4.5, 17, -7], "cubes": [
        { "origin": [2, 14.5, -7.5], "size": [5, 5, 1], "uv": [44, 60] }
      ] },
      { "name": "camera", "parent": "hull", "pivot": [4.5, 28, 0] },
      { "name": "seat_front_right", "parent": "hull", "pivot": [4.5, 12, 4] },
      { "name": "seat_front_left", "parent": "hull", "pivot": [-4.5, 12, 4] },
      { "name": "exit_right", "parent": "hull", "pivot": [26, 0, 4] },
      { "name": "exit_left", "parent": "hull", "pivot": [-26, 0, 4] },
      { "name": "wheel_left1", "parent": "hull", "pivot": [-14, 6, -13], "cubes": [
        { "origin": [-16, 0, -15.5], "size": [4, 12, 5], "uv": [0, 72] },
        { "origin": [-16, 0, -15.5], "size": [4, 12, 5], "uv": [0, 72], "pivot": [-14, 6, -13], "rotation": [45, 0, 0] },
        { "origin": [-16, 0, -15.5], "size": [4, 12, 5], "uv": [0, 72], "pivot": [-14, 6, -13], "rotation": [90, 0, 0] },
        { "origin": [-16, 0, -15.5], "size": [4, 12, 5], "uv": [0, 72], "pivot": [-14, 6, -13], "rotation": [135, 0, 0] }
      ] },
```

A wheel is four boxes around one centre, turned 0, 45, 90 and 135 degrees. They make an octagon.
The texture is `assets/demo/textures/entity/buggy.png`. Its size is `texture_width` x `texture_height`.

#### The solid shape

The collision model has the boxes that touch the world. All its bones are under `collision`. The wheels have the same names and pivots.
A bone that ends in `_interact` is a place at which the player points. It is not solid.

```json assets/demo/bedrock/collision/buggy.json
      { "name": "seat_front_right_interact", "parent": "collision", "pivot": [4.5, 17, 1], "cubes": [
        { "origin": [1, 13, -3], "size": [7, 9, 9], "uv": [0, 0] }
      ] },
      { "name": "seat_front_left_interact", "parent": "collision", "pivot": [-4.5, 17, 1], "cubes": [
        { "origin": [-8, 13, -3], "size": [7, 9, 9], "uv": [0, 0] }
      ] },
      { "name": "rear_interact", "parent": "collision", "pivot": [0, 9, 23], "cubes": [
        { "origin": [-5, 7, 21], "size": [10, 5, 4], "uv": [0, 0] }
      ] }
    ]
  }]
}
```

#### The document

`General` makes the item. `Model` names the drawn model and the parts that move.

```json data/demo/platforms/buggy.json
{
  "General": {
    "Name": { "en": "Buggy", "ru": "Багги" },
    "Usage": "Look at a seat and press [{key.mcs.bind.interact}] to get in.",
    "Stack": 1,                                     // makes the item
    "Order": 1,                                     // place in the creative tab
    "Icon": {}                                      // the item shows the model
  },
  "Model": {
    "File": "bedrock/buggy.json",
    "Texture": "textures/entity/buggy.png",
    "Bones": [                                      // the steering wheel turns 90 degrees at full steering
      { "Bone": "steering_wheel", "Motion": "turn", "Drive": [{ "Channel": "steer" }], "Axis": [0, 0, -1], "RotationGain": 90 }
    ]
  },
  "Link": { "Guidance": "pilotable" },              // a driver controls it, not a route
```

`Body` has the solid shape and the masses. The sum of the groups is the mass of the craft: 640 kg.

```json data/demo/platforms/buggy.json
  "Body": {
    "Collision": {
      "Model": "bedrock/collision/buggy.json",
      "CenterOfMass": [0, 9, 1],                    // pixels of the model
      "Armor": "mcs:open",
      "Groups": [                                   // the mass of the craft is the sum of these masses, in kg
        { "Id": "collision", "Bones": ["collision"], "Mass": 560 },
        { "Id": "wheel_left1", "Bones": ["wheel_left1"], "Mass": 20, "Health": 60 },
        { "Id": "wheel_right1", "Bones": ["wheel_right1"], "Mass": 20, "Health": 60 },
        { "Id": "wheel_left2", "Bones": ["wheel_left2"], "Mass": 20, "Health": 60 },
        { "Id": "wheel_right2", "Bones": ["wheel_right2"], "Mass": 20, "Health": 60 }
      ]
    },
    "Hull": { "Health": 400 },
    "Water": { "Density": 7850 }                    // it sinks. Without this key, it floats
  },
```

`Crew` has the cameras and the seats. `Bone` is the place of the player, and `Exit` is the place after the exit.
`Interact` is a zone of `Use`. `Eye` with `own` gives the passenger the usual camera of the game.

```json data/demo/platforms/buggy.json
  "Crew": {
    "Session": { "RequiresPower": false },          // no battery. Without this key, no player can enter it
    "Camera": { "Views": ["chase", "first"], "Chase": { "Distance": 6, "FollowPitch": true } },
    "Seats": [
      { "Id": "front_right", "Label": "Driver", "Bone": "seat_front_right", "Exit": "exit_right",
        "Interact": "seat_front_right", "Drive": true, "Visible": true, "Group": "collision" },
      { "Id": "front_left", "Label": "Passenger", "Bone": "seat_front_left", "Exit": "exit_left",
        "Interact": "seat_front_left", "Visible": true, "Eye": "own", "Group": "collision" }
    ]
  },
```

`Drive` connects the parts: a fuel tank, an engine, a gearbox and one drive for each wheel. To calculate `Spring`,
divide the weight on one wheel by the compression that you want. Here one wheel has 160 kg, so its weight is 1570 N. A
compression of 0.127 m gives 12400 N/m.

```json data/demo/platforms/buggy.json
  "Drive": {
    "Type": "ground",
    "Control": { "AltitudeHold": true, "Mix": { "yaw": [{ "Channel": "roll" }, { "Channel": "yaw" }] } }, // the keys A and D steer
    "Propulsion": {
      "Stores": [{ "Id": "tank", "Resource": "fuel", "Fuel": "diesel", "Volume": 40, "Initial": 40 }], // litres
      "Units": [{
        "Engine": "buggy",                          // engines/buggy.json
        "Gearbox": "buggy",                         // gearboxes/buggy.json
        "Drives": [                                 // one for each id in Gear.Drives
          { "Type": "wheel", "Drive": "fl", "Axis": [0, 0, -1] }, { "Type": "wheel", "Drive": "fr", "Axis": [0, 0, -1] },
          { "Type": "wheel", "Drive": "rl", "Axis": [0, 0, -1] }, { "Type": "wheel", "Drive": "rr", "Axis": [0, 0, -1] }
        ]
      }]
    },
    "Gear": {
      "BridgesSteps": true,                         // it can drive up a block
      "Drives": [{ "Id": "fl" }, { "Id": "fr" }, { "Id": "rl" }, { "Id": "rr" }],
      "Wheels": [                                   // the two front wheels have Steer
        { "Bone": "wheel_left1", "Radius": 6, "Width": 4, "Tyre": { "AirVolume": 40, "RimRadius": 3 }, "Drive": "fl", "Steer": { "Axis": [0, 1, 0], "Limit": 30 },
          "Suspension": { "Style": "slider", "Axis": [0, 1, 0], "Travel": [-2, 4], "Spring": 12400, "Damper": 1050 } },
        { "Bone": "wheel_right1", "Radius": 6, "Width": 4, "Tyre": { "AirVolume": 40, "RimRadius": 3 }, "Drive": "fr", "Steer": { "Axis": [0, 1, 0], "Limit": 30 },
          "Suspension": { "Style": "slider", "Axis": [0, 1, 0], "Travel": [-2, 4], "Spring": 12400, "Damper": 1050 } },
        { "Bone": "wheel_left2", "Radius": 6, "Width": 4, "Tyre": { "AirVolume": 40, "RimRadius": 3 }, "Drive": "rl",
          "Suspension": { "Style": "slider", "Axis": [0, 1, 0], "Travel": [-2, 4], "Spring": 12400, "Damper": 1050 } },
        { "Bone": "wheel_right2", "Radius": 6, "Width": 4, "Tyre": { "AirVolume": 40, "RimRadius": 3 }, "Drive": "rr",
          "Suspension": { "Style": "slider", "Axis": [0, 1, 0], "Travel": [-2, 4], "Spring": 12400, "Damper": 1050 } }
      ],
      "Drivetrain": {
        "Steering": "ackermann",                    // the front wheels turn
        "MaxSpeed": 18,                             // blocks per second
        "Acceleration": 5,                          // blocks per second squared
        "Brake": 8,                                 // blocks per second squared
        "SteerTime": 0.4,                           // seconds from the centre to the limit
        "SteerLimit": [[4, 1.0], [6, 0.65], [10, 0.24], [14, 0.12], [18, 0.075]], // [speed, part of Limit]: less steering at a high speed
        "Differentials": [                          // the four wheels can turn at different speeds
          { "Id": "front", "Slots": ["fl", "fr"] }, { "Id": "rear", "Slots": ["rl", "rr"] },
          { "Id": "centre", "Groups": ["front", "rear"] }
        ]
      }
    }
  },
```

`Weapons.Attack` says how a player can pick the craft up. `Use` has the zones, and `Effects` has the sounds of the wheels and of hits.

```json data/demo/platforms/buggy.json
  "Weapons": { "Attack": ["mcs:attack_wrench"] },   // a player picks the buggy up only with a wrench
  "Use": {
    "InteractZones": [
      { "Id": "seat_front_right", "Trigger": "hover", "Rows": [] }, // the row to get in comes from Interact of the seat
      { "Id": "seat_front_left", "Trigger": "hover", "Rows": [] },
      { "Id": "rear", "Trigger": "hover", "Rows": ["mcs:fuel", "mcs:pickup_wrench"] }
    ]
  },
  "Effects": {
    "Cues": [
      { "Set": { "From": "mcsp:wheels_on_ground" } },
      { "Set": { "From": "mcsp:hull_hits" } }
    ]
  }
}
```

#### The engine and the gearbox

`From` takes a bundled engine with its sounds. The buggy has less power and a lighter crankshaft.

```json data/demo/engines/buggy.json
{
  "From": "mcsp:ural4320",                          // the sounds and all other values come from this engine
  "Drive": { "Power": 40, "Inertia": 0.4 },         // kW, kg m2
  "Effects": { "Sounds": { "At": [0, 12, 15] } }    // the place of the sound, in pixels of the model
}
```

```json data/demo/gearboxes/buggy.json
{
  "Ratios": [3.6, 2.0, 1.35, 1.0],                  // the gears to the front
  "Reverse": 3.6,
  "FinalDrive": 4.1,
  "UpShift": [1900, 1900, 1900, 1900],              // turns per minute, for each gear
  "DownShift": [0, 900, 1000, 1100],                // turns per minute, for each gear
  "Converter": { "StallRatio": 1.0 }                // replaces a clutch
}
```

#### Drive it

1. Make the archive again, as in section 4. Start the game.
2. Right-click the top of a solid block with the buggy. Look at a seat, and press the key that the mark shows.
3. The card on the screen shows the keys of the craft, also the key that starts the engine.

### 6. What to change next

| To make | Change |
|---|---|
| A faster craft | `MaxSpeed` and `Acceleration` of `Drivetrain`, then `Power` of the engine |
| A heavier craft | `Mass` of the groups, then `Spring` and `Damper` in the same ratio |
| A craft that does not roll over | A lower `CenterOfMass`, or smaller values in `SteerLimit` |
| Doors, lamps, a weapon, paints | [PACK-AUTHORING-GUIDE.md](#how-to-make-a-pack), "Vehicles (platforms)" |
| A tank, a drone, an aircraft, a helicopter, a weapon | The walkthrough: [crafts/README.md](#how-to-make-a-craft-a-weapon-or-a-mine) |

All keys of this page: [platforms](pack-format/platforms.md), [engines](pack-format/engines.md),
[gearboxes](pack-format/gearboxes.md) and [mcs-pack](pack-format/mcs-pack.md).

## How to make a pack

This page is for a person or an AI that makes a pack for the mod MCS (`mcs`). You do not need Java or the source code.
The engine has no content of its own. Each craft, weapon, armour item, sight, round and sound comes from a pack.

### How to use this page

1. Read "Pack basics". All other sections use it.
2. Read the section for the thing that you make. A weapon with a sight needs "Hand weapons" and "Sights and optics".
3. For a craft, a weapon or a mine, start with the walkthrough of its kind in [crafts/README.md](#how-to-make-a-craft-a-weapon-or-a-mine).
4. Take each name of a bone, a zone, a seat or a mount from [NAMES.md](#names-in-a-pack).
5. Take each key from the reference, [pack-format](pack-format). Do not guess a key.
6. If a bundled pack has a similar thing, start from it with `From`. Write only the differences.

If this is your first pack, make [the first pack](#your-first-pack) before you read this page.
If you are an AI, obey the [rules for an AI](#if-you-are-an-ai).

#### The reference

| File | Content |
|---|---|
| `pack-format/<type>.md` | Each key of a document type: its type, unit, default and description |
| `pack-format/schema/<type>.schema.json` | The JSON schema for an editor |
| `pack-format/keys.txt` | All keys of all types in one file, for a search |

`<type>` is the folder of the document, for example `platforms` or `presets/mounts`.
This page gives a key as a path from the root of the document: `Body.Collision.Groups[].Mass`.
`[]` is one row of a list. `{}` is one value of a map.
`[Type=wheel]` is a block whose key `Type` has this value: `Drives[][Type=wheel].Axis`.
A list of cues has its name two times in the reference: `Effects.Cues.Cues[]` is one row of the list `Effects.Cues`.

#### The examples

The word after `json` at the start of an example is the document type.
An example with a file path in its first line is a full document. The path is a comment. Do not copy it.
Each other example is a part of a document, and its keys start at the root.

### Pack basics

A pack is a mod file (`.jar`) with only resources. `<pack>` is the id of the pack. It has only a-z, 0-9 and `_`.

#### Files of a pack

```
<pack>.jar
  mcs-pack.json                       the pack: its id, its name, its section in the creative tab
  pack.mcmeta                         {"pack": {"description": "...", "pack_format": 15}}
  META-INF/mods.toml                  for Forge 1.20.1
  META-INF/neoforge.mods.toml         for NeoForge
  data/<pack>/<type>/<id>.json        the documents
  assets/<pack>/bedrock/              the models
  assets/<pack>/bedrock/collision/    the collision models
  assets/<pack>/animations/           the clips
  assets/<pack>/textures/             the textures
  assets/<pack>/sounds/               the sounds
  assets/<pack>/models/item/          the item models
  assets/<pack>/lang/                 the texts that have a language key
```

The folder is the type of a document. The file name without `.json` is its id.
NeoForge 1.21.1 has different names for some folders of Minecraft: `recipes` is `recipe`, `functions` is `function`,
`tags/items` is `tags/item`. One file can have both. The folders of MCS have the same name in all versions.

##### mcs-pack.json

Keys: [mcs-pack.md](pack-format/mcs-pack.md). `Id` is the mod id of `mods.toml`.

```json mcs-pack
{
  "Id": "demo",
  "Name": "Demo",
  "After": ["mcs", "mcsp"],
  "Tab": {}
}
```

- `After` gives the packs that load before this pack. Add each pack whose documents or sounds you use.
- `Tab` puts the items of the pack in the creative tab "MCS". An empty block is sufficient: [The section in the creative tab](#the-section-in-the-creative-tab).
- `Addon` is only for a mod with Java code: the class that starts it. A pack with only resources does not have this key.
- `Defaults` gives the usual view and link devices. For other types, one document can have `"General": {"Default": true}`.
  This applies to platforms, projectiles, batteries, objects and armour.

##### mods.toml

```toml
modLoader="lowcodefml"
loaderVersion="[47,)"
license="All Rights Reserved"

[[mods]]
modId="demo"
version="1.0.0"
displayName="Demo"

[[dependencies.demo]]
modId="mcs"
mandatory=true
versionRange="[1.0.0-beta.29,)"
ordering="AFTER"
side="BOTH"
```

Add one `[[dependencies.demo]]` block for each pack in `After`.
`neoforge.mods.toml` has the same content, with `loaderVersion="[4,)"` and `type="required"` as the replacement of `mandatory=true`.

#### Ids

- An id without a prefix is an id of your pack: `scout_helmet`, `bedrock/scout_helmet.json`.
- An id with a prefix is an id of that mod: `mcsp:armor_plate`, `minecraft:coal`.
- If your pack does not have the document, the game looks for an id without a prefix in the other packs, in load order.
  Always write the prefix for a document of a different pack.
- A sound id `demo:gun/shot` is the file `assets/demo/sounds/gun/shot.ogg`.

#### Rules for a JSON file

- A line can have a comment after `//`.
- `"$schema"` can point to the schema file. The game ignores this key.
- An unknown key is an error. A key with a new name is also an error, and the message gives the new name.
- A name of a bone, mount, seat, round or device that does not exist is an error.

To use a different document as the start, write `From`:

| Write | Result |
|---|---|
| `"From": "<id>"` at the root | The document starts as a copy of a document in the same folder |
| `"Template": true` at the root | The document is only a parent. The game does not register it |
| An object | Its keys go into the object of the parent |
| A list or a value | It replaces the list or the value of the parent |
| An object in place of a list whose rows have an `Id` | It changes the rows by their `Id`. `null` removes a row. A new `Id` adds a row at the end |
| `null` | It removes the key of the parent |
| `"..."` as the first row of a list | The rows of the parent stay, and your rows come after them. If the parent does not have this list, the game stops: write the list without `"..."` |

`From` also operates in some rows. The row then starts from a file of a shared folder:

| Row | Folder |
|---|---|
| A row of `Weapons.Mounts` | `presets/mounts` |
| An option of `Crew.Hand.Parts` or `Wear.Parts` | `presets/parts` |
| `Limbs` of a seat | `presets/limbs` |
| `Lens` of an aim | `presets/lenses` |
| A row of `Crew.Screens` | `presets/screens` |
| A cue | `cues` |
| `{"Set": {"From": "<id>"}}` in a list of cues | `cue_sets` |

The files and the sounds of a parent stay in the pack of the parent. You do not copy them.

To change one row of a list, write its `Id`:

```json
"Body": { "Collision": { "Groups": { "battery": { "Mass": 0.9 } } } }
```

To change a document of a different pack, write a patch: [patches.md](#how-to-change-a-document-of-a-different-pack).

#### Change a present part

You can take a part that is there, for example a battery, and change its model or its data on your craft. You need no new item.
In place of the id, write an object with `From` and the keys that change:

```json
"Batteries": [
  {
    "Id": {
      "From": "fpvdrones:default",
      "Capacity": 6600,
      "Model": {
        "File": "bedrock/my_battery.json",
        "Texture": "textures/entity/my_battery.png"
      }
    },
    "Name": "item.fpvdrones.battery",
    "Attach": { "Bone": "battery_mount", "Offset": [0, 2.5, 0] }
  }
]
```

- The other keys are the keys of that document, here [batteries.md](pack-format/batteries.md). A key that you do not write keeps its value.
- The change applies only to this craft. On a different craft and in the hand, the part stays as it was.
- The item of the original part fits. When a player takes the part off, the item of the original comes back.
- A battery keeps its share of the charge: 50 % in the hand is 50 % on the craft.
- The origin of the new model is at the place that `Attach` of the row gives.
- A file without a prefix is a file of your pack. A file of the original stays in its pack.
- A wrong key, bone or id is an error at the load. The message gives its place in your craft.
- A change in place cannot have `Model.Clips`. For a different animation file, make a document with `From` and use its id.

These keys take a changed part:

| Key | Part |
|---|---|
| `Drive.Batteries[].Id` | A battery |
| `Weapons.Mounts[].Projectile`, `Points[].Projectile` | A round on a craft |
| `Drive.Flight.Warhead` | The warhead of a craft |
| `Wear.Projectiles[].Id` | A round on an armour |
| `Engine`, `Gearbox` and `Drives[]` of `Drive.Propulsion` | A part of the drive |
| `Link.Receivers[].Device`, `Weapons.Mounts[].Device`, `Crew.Devices[].Device` | A receiver, a jammer, a radar or a remote |
| `Crew.Camera.Interface`, `Interface` of a camera action | The interface on the picture |
| `Platform` and `Object` of a group of the map editor | A craft or an object |
| `Protection.Insert.Hand` of an armour | The hands that a player sees while a plate goes in |
| `General.DropsAs` | The craft that an item becomes on the ground. Start the game again after you change it |

Some keys only ask for a part: `Accepts` of a ramp, `Device` of a view, `Preloaded` of an armour, `Battery` of a group.
They have an id and no object.
The id there also fits each changed part of that document.

This receiver takes the signal of a remote of your pack:

```json
"Receivers": [
  {
    "Device": {
      "From": "fpvdrones:receiver",
      "Receive": {"Transmitters": ["my_remote"]}
    }
  }
]
```

A changed craft or object has the item of its original. This item keeps the change, so a player puts the same changed craft down again.
If you change or remove the change in your pack later, a saved craft and its item get the original document.

The look of a battery, a round, the model of a mount and a headset is the same block `Model`:

| Key | Use |
|---|---|
| `File`, `Texture` | The model and its texture |
| `Bone` | The game draws only this bone and its children. Use it for a part that is in the model of the craft. The part then needs its own `Collision`, or it has none |
| `HideBones` | The game does not draw these bones and their children. The collision does not change |
| `Layers` | More textures on the texture: [Paints and layers](#paints-and-layers) |
| `Decor` | More models on the model: [Decor](#decor). A headset does not have it, and its layers have no `While` |

- The solid shape comes from `bedrock/collision/<file>.json`, so give a new model its collision file.
- A condition of `Layers` and `Decor` reads the variables of the craft. In flight, on a vest and in the hand, only the rows with no `While` show.
- To hide a part, put it in its own bone in the model, beside the other bones and not above them.

This mount takes the TM-62 without its fuze and with a tape. In a vest, the TM-62 stays as it was:

```json
"Projectile": [
  {
    "From": "fpvdrones:tm62",
    "Model": {
      "HideBones": ["fuze"],
      "Layers": [{"Id": "tape", "Texture": "textures/entity/my_mine_tape.png"}]
    }
  }
]
```

Example: the battery and the mine of `fpvdrones:molniya1`.

#### Document types

| Folder | One document is |
|---|---|
| `platforms` | A craft, a hand weapon, a magazine, or a different object that a player holds or that has physics |
| `objects` | An object at a fixed place: a ramp, a launcher, a [mine](#mines-and-charges) |
| `projectiles` | A round: its flight, its damage, its effects |
| `armor` | A helmet, a vest or a plate |
| `items/<kind>` | An item that has no other document |
| `engines`, `gearboxes`, `propulsors` | A part of a drive that crafts share |
| `batteries`, `devices` | A battery. A remote, goggles, a controller or a receiver |
| `interfaces`, `views` | The picture with instruments. The view of a pilot |
| `cues`, `cue_sets`, `particles` | An effect, a list of effects, particles |
| `cards` | A hint that the screen shows: see [Tips on the screen](#tips-on-the-screen) |
| `squads` | A group of NPCs |
| `pages` | A page of a cockpit screen: see [A page of a screen](#a-page-of-a-screen) |
| `winds` | One kind of wind: see [Winds](#winds) |
| `thermal`, `weapon_damage`, `attenuation` | Tables for the heat picture, for the damage of weapons of other mods, for the radio link |
| `presets/classes` | The class of a vehicle, which gives it a horn: see [The horn](#the-horn) |
| `presets/<kind>` | A part of a document that documents share |

#### Items

A platform, an object, a projectile, a battery or an armour document with `General.Stack` makes an item.
Keys: block `General` of the reference page of the type.

- `Name` is the name. `Short` is the name on a small card. `Usage` is the text that the player sees with Shift.
- `Usage` can show a key: `[{key.mcs.bind.interact}]` or `[{key.keyboard.n}]`.
- `"Icon": {}` draws the model of the item as its icon.
- `"Unfinished": true` puts a mark on an item that is not complete.

An item without a different document is a file in `items/<kind>`. The kinds are `tools`, `blocks`, `ammo`, `batteries`, `vests`,
`plates`, `cans`, `remotes`, `goggles`, `controllers`, `planners`, `propellers`, `weights`, `mounts`, `parts` and `tows`.

```json items/parts
// data/demo/items/parts/utility_pouch.json
{
  "General": {
    "Name": "Utility Pouch",
    "Usage": "Put it in the pouch slot of a Scout Carrier.",
    "Stack": 1,
    "Order": 4,
    "Icon": { "Model": "bedrock/parts/utility_pouch.json", "Texture": "textures/armor/scout_carrier.png", "Size": 0.85 }
  }
}
```

An item without `Icon` uses `assets/<pack>/models/item/<item>.json`, a usual item model of Minecraft.
If there is no such file, the item shows the placeholder `mcs:item/miguel`. `<pack>` is your pack, also when the document starts with `From`.

A player gets an item from the creative tab. For survival, add a usual Minecraft recipe with the id `<pack>:<item>`.
Its file is in `data/<pack>/recipes` for 1.20.1 and in `data/<pack>/recipe` for 1.21.1. The two versions of Minecraft have different keys in it.

#### The section in the creative tab

The packs are in one creative tab with the name "MCS". Each pack is a section in it. A pack with `"Own": true` has its own tab. A section can have a picture at its top. Then come the items of the pack.
The sections go down in the order of `Order` in `Tab`: the lowest number is at the top. The sections with no `Order` come after them, in the load order of the packs.
FPV Drones, MCSP and WW2 Vehicles have an `Order`, so your pack comes after them if it has none. The items of a section are in the order of `General.Order`.

The key `Tab` of `mcs-pack.json` makes the section. A pack with no `Tab` has no section.
Keys: [mcs-pack.md](pack-format/mcs-pack.md).

```json mcs-pack
{
  "Id": "demo",
  "After": ["mcs", "mcsp"],
  "Tab": {
    "Banner": { "Texture": "textures/gui/tab/demo.png", "Frames": 24, "FrameRate": 12,
      "Link": "https://example.org" }
  }
}
```

With no `Banner`, the section has only its items and starts on a new row. To give the section a picture:

1. Draw a picture of 160 x 16 pixels. It takes one row of slots. A height of 34 or 52 pixels takes 2 or 3 rows.
   Draw the name of the pack in the picture, because the game does not write it.
2. Save it as a PNG in `assets/<pack>/textures/gui/tab/`. Write its path in `Banner.Texture`.

To animate the picture, put all frames in one PNG, one below the other. If one column is too high, continue in a second column to the right. `Frames` is their number and `FrameRate` is the frames in one second.
24 frames of 160 x 16 pixels make a PNG of 160 x 384 pixels. The PNG can have a width and a height of 8192 pixels at most.

To open a page with a click on the picture, write its address in `Link`. The address must start with `https://`.
A picture with a `Link` gets the light of an item under the pointer. After a click the game shows the address and asks the player.

Minecraft does not read a GIF. The tool `banner.py` of the pack kit makes the PNG from a GIF, and prints the block `Banner`.
It needs Python with the module Pillow:

    python banner.py demo.gif assets/demo/textures/gui/tab/demo.png

The frames of the GIF can have different durations. The tool repeats frames to get one equal step.
If a part of the art is finer than one pixel of the picture, the tool makes a larger PNG. It prints each of these changes.

If the size of the PNG is wrong, the game stops and the error gives the correct sizes. A PNG that is larger by a whole number (320 x 68) is also correct.

`"Own": true` gives the pack a separate creative tab. Its title is `Title` and its icon is `Icon`. It can have a `Banner` too. The tab "MCS" does not show `Title`.
It has the `Icon` of its first section.
A section always shows all its items. A player cannot close it.

#### Texts

Write a text in the JSON as a string, or as a map of languages: `{"en": "Rifle", "ru": "Винтовка"}`.
The game shows the language of the player. If there is no such text, it shows the English text.

A translator can use a language file. `/mcs pack lang <pack> [<lang>]` writes all texts of a pack to one.
A text in a language file replaces the text in the JSON.

Some labels are a language key and not a text. They are `Label` of a menu row and `Label` of a plate slot.
Write these texts in `assets/<pack>/lang/en_us.json`.

#### Models

All models are Bedrock geometry files from Blockbench. Export them in the format 1.12.0.

- The file must have one geometry. The game reads only the first.
- 16 pixels are 1 block, and 1 block is 1 metre. Y is up. The front is -Z. A standing player is 29 pixels high.
- Many bundled vehicles are 1.2 to 1.5 times larger than the real ones, so that players fit in the cab.
  Their masses and speeds are real.
- Side names: [NAMES.md](#names-in-a-pack), section "Rules". Worn armour has a different rule, see "Armour and outfits".
- Each bone name occurs one time in a file. The game finds a bone only by its full name, with the same small and capital letters.
- Each cube needs `uv`, also in a collision model. A cube without `uv` is an error for the full file.
  `"uv": [u, v]` is the top left corner of its place on the texture. For a cube of the size `[x, y, z]`, the place is
  2 * (x + z) pixels wide and y + z pixels high.
- The size of the texture must be `texture_width` x `texture_height` of the model.
- A bone can have a `parent` that is not in the file. The model then sits on that bone of the carrier.
- `"File": "bedrock/a.json+b.json"` joins two models of one pack. If the two files have the same bone, the game uses the first.

A collision model gives the solid shape:

- All its bones are under the bone `collision`.
- Each cube is a box. Each `poly_mesh` is a convex shape. The game cuts a shape with hollows into a maximum of 32 convex shapes.
- A bone `<name>_interact` is a place that the player points at. It is not solid.

Clips are Bedrock animation files. The game reads rotation, position, scale and sound effects.
Write numbers. An expression (Molang) is an error.
A document names a clip as `demo:animations/rifle.animation.json#fire`, or as `#fire` with the file in `Model.Clips`.

#### Sounds and effects

A sound is an `.ogg` file with one channel. `Loudness` is its level in dB at 1 m.
A sound of 100 dB is heard up to 64 blocks away. Each 25 dB more doubles this distance. The limit is 1024 blocks.

A cue is one effect: a sound, particles, a lamp, a shake of the camera, a clip.
One of three keys starts it:

| Key | The cue plays |
|---|---|
| `On` | When an event occurs |
| `When` | Each time a condition becomes true |
| `While` | For as long as a condition is true |

A cue file in `cues` has only the effect. The document that uses it adds the start:

```json cues
// data/demo/cues/hatch_close.json
{
  "Sound": {
    "Loudness": 70,
    "Layers": [{ "Sample": "demo:hatch/close_0", "Variants": ["demo:hatch/close_1"], "Curve": [[0, 1], [1, 0]] }]
  }
}
```

A layer needs `Curve`, `Until` or `Zone`. `Curve` gives the volume by the distance: 0 is at the sound, 1 is at the limit.

```json platforms
"Effects": {
  "Cues": [
    { "When": { "mech.hatch_driver.at": "shut" }, "From": "hatch_close", "Bone": "hatch_driver" },
    { "Set": { "From": "mcsp:hull_hits" } }
  ]
}
```

Before you make an effect, look in `cues` and `cue_sets` of the bundled packs. Shared sets: [crafts/README.md](#how-to-make-a-craft-a-weapon-or-a-mine).

Events for `On`:

| Host | Events |
|---|---|
| Craft | `hit`, `release`, `board`, `leave`, `contact`, `tyre_puncture`, `tyre_burst`, `shift_up`, `shift_down`, `touch`, `grip`, `regrip`, `jolt`, `mark` |
| Object | `hit`, `release`, `board`, `leave`, `mark` |
| Mount | `fire` |
| Round | `launch`, `ignite`, `impact`, `detonate`, `ricochet`, `flight`, `debris`, `passby` |
| Hand weapon | `draw`, `holster`, `drop`, `inspect`, `fit`, `release`, `bump`, `zoom`, `mark` |
| Armour | `step`, `hit`, `insert`, `inserted`, `fit` |

#### Conditions and variables

A condition is a block of variables. It is true when all its rows are true:

```json platforms
"Effects": {
  "Cues": [
    {
      "While": {
        "engine_on": true,
        "speed": { "Min": 1.5, "Max": 8 },
        "Not": { "ground_material": "" },
        "Any": [{ "steer": { "Max": -0.25 } }, { "steer": { "Min": 0.25 } }]
      },
      "From": "mcsp:track_dirt"
    }
  ]
}
```

| Row | True when |
|---|---|
| `"<variable>": <value>` | The variable has this value: `true`, `false`, a number or a word |
| `"<variable>": {"Min": n, "Max": n}` | The number is in the range. One of the two keys is sufficient |
| `"Not": {...}` | The condition in the block is not true |
| `"Any": [{...}, {...}]` | One condition of the list, or more, is true |

| Variables of a craft | Values |
|---|---|
| `engine_on`, `on_ground`, `controlled`, `seated`, `parked`, `braking`, `reverse`, `in_water`, `anchored`, `locked` | true or false |
| `battery_fitted`, `battery`, `fuel`, `link_lost`, `control_lost`, `prelaunch`, `rounds_loaded`, `aim_zoom`, `thermal_view` | true or false |
| `rth` | true while the craft returns home by itself. A route from the map does not set it |
| `speed`, `vertical_speed`, `airspeed`, `throttle`, `rpm`, `drive_gear`, `terrain_distance`, `water_depth`, `slip` | number |
| `steer` | number: the turn of the vehicle, from -1 (full left) to 1 (full right). Wheels give it by their angle, tracks by the difference of their speeds |
| `hull_hp` (0 to 1), `rain_strength` (0 dry, 1 rain, 2 thunder), `fuel_liters`, `battery_ticks` | number |
| `wind_speed` | number: the level wind at the carrier in metres per second |
| `wind_angle` | number: where the wind comes from, in degrees clockwise from the nose. 0 is ahead, 90 is from the right |
| `wind_rise` | number: the vertical wind in metres per second. A positive value goes up |
| `engine_state` | `off`, `starting`, `running` |
| `ground_material`, `terrain_material`, `terrain_block`, `fire_mode`, `weapon`, `link_channel` | word |
| `mech.<mechanism>.at` | the state in which a mechanism is, for example `open` |
| `key.<action>`, `seat.<seat>.occupied` | true or false |
| `mount.<mount>.spin`, `.heat`, `.rounds`, `.empty`, `.reload` | the state of a mount |
| `part.<slot>` | the id of the fitted option |
| `part.<slot>.<tag>` | true, if the fitted option has this word in `General.Tags` |
| `tyre.<bone>.state` | `ok`, `leak`, `flat`, `rim` |

A hand weapon also has `still`, `firing`, `rest`, `sneak` and `crawl` (true or false), and `aim`, `sprint` and `cant` (0 to 1).
A craft also has `jammer` (true or false) for [its jammer](#a-jammer-on-a-craft), and `detector` (0 to 1) for [its mine detector](#mine-detector).
A charge has [more variables](#what-sets-off-a-charge).
A craft or an object can add its own variables in `Effects.Variables`. An error message gives the known names.

`airspeed` is the speed through the air. `speed` is the speed over the ground. With no [wind](#winds), the two speeds agree in level motion.
The `wind_` variables give the real wind. They do not use `Body.Physics.WindScale`.

#### The sound of the air

Only the pilot of a craft hears this loop. It becomes louder with the speed through the air. Add one row to `Effects.Cues`:

```json
{"While": {"airspeed": {"Min": 8}}, "From": "fpvdrones:air_rush", "Gain": {"Start": 12, "End": 45}}
```

- `Start` is the speed, in blocks per second, below which the loop is silent. `End` is the speed at which it is fully loud.
  For a fast craft, increase `End`. The loop is then at a third of its level at 40 % of the way from `Start` to `End`.
- Use `fpvdrones:air_rush` for a craft that the pilot steers. Use `fpvdrones:air_rush_camera` for a craft with a camera operator.
  It is quieter.
- Keep `Min` of `While` at `Start` or below it. If you do not, the loop stops while the pilot can hear it.
- The pitch follows the speed over the ground, not the speed through the air.

#### Load, test and correct

1. Put the pack in the folder `mods` and start the game.
2. If a file has an error, the game stops. The console and the crash report list each error with its file and its key.
3. Correct all errors. Start the game again.
4. After each change, make the `.jar` again with the game closed. The game keeps the file open and does not see a new one.
   If the game loads the pack from a folder, as in a Gradle project, use `/mcs pack reload` in a world. It needs permission level 2.
   If there is an error, the old data stays. The chat shows 20 errors, and the console shows all of them.
5. `/mcs squad <id>` makes the members of a squad around you. `/mcs squad clear` removes them. All commands: COMMANDS.md.
6. Look in the log for `MCS assets: missing`. These lines give each texture and each sound that a document names and that does not exist.

#### Checklist for a new pack

1. Write `mcs-pack.json`, `pack.mcmeta` and the two `.toml` files.
2. Write one document for each thing: `platforms`, `projectiles`, `armor`, `objects`.
3. Give `General` with `Name` and `Stack` to each thing that is an item.
4. Write a file in `items/<kind>` for each other item.
5. Export the models and the collision models.
6. Add the textures and the sounds.
7. Load the game and correct each error.

### Armour and outfits

An armour item is one document in `armor` and one model that the player wears.
Keys: [armor.md](pack-format/armor.md). `Type` is `vest` for each item that the player wears, also a helmet. `plate` is a separate plate.

| File | Content |
|---|---|
| `data/<pack>/armor/<id>.json` | The armour: its item, its protection, its modules |
| `assets/<pack>/bedrock/<id>.json` | The model on the player |
| `assets/<pack>/textures/armor/<id>.png` | The texture |
| `assets/<pack>/bedrock/parts/<module>.json` | The model of a module |
| `data/<pack>/presets/parts/<module>.json` | A module that more than one armour item uses |

#### Protection

`Protection.Plate` is the protection of the item itself: a helmet or a separate plate.
`Protection.Plates` is a list of slots. The player puts plates in them. An item can have the two.

When a round or a fragment hits a plate, the game does these steps:

1. It finds the plate by the direction and by the part of the body: `Facing`, `Arc` and `Region`.
2. It calculates the thickness on the path of the round: `Thickness` divided by the cosine of the angle.
3. It compares this thickness with `Rules.PenetrationDepth` of the round.

| Result | Damage to the player | Wear of the plate |
|---|---|---|
| The plate stops the round, or the round ricochets | damage x `Blunt` | damage |
| The round goes through | damage x the larger of `Blunt` and (1 - the share that the plate takes) | damage x this share |

- A plate whose wear is `Durability` does not protect. `Durability` 0 is a plate that does not wear.
- A round ricochets if its angle is larger than `Ricochet` and it is not too strong for the plate (`Overmatch`).
- A fragment does not ricochet.
- `Class` is only a number for the player. It does not change the protection.

A slot takes only the items of its `Accepts`. To let a bundled vest take your plate, [patch](#how-to-change-a-document-of-a-different-pack) the vest.
Change the slot by its `Id`: `"Protection": { "Plates": { "<slot>": { "Accepts": ["..."] } } }`.
Your `Accepts` replaces the list of the slot, so write its present items too.

Values of the bundled armour:

| Item | Class | Thickness | Durability | Ricochet | Blunt |
|---|---|---|---|---|---|
| `mcsp:helmet` | 2 | 2.5 mm | 12 | 55° | 0.25 |
| `mcsp:armor_plate` | 4 | 9 mm | 64 | 90° | 0.15 |
| `mcsp:side_plate` | 3 | 6 mm | 32 | 90° | 0.2 |

The key K puts plates from the inventory into the vest that the player wears.
A right click with a plate on a different player puts it into the vest of that player.
`Protection.Insert` sets the times, and `Insert.Hand` is the platform that shows the hands (`mcsp:plate_hands`).

#### The model on the player

Make the model around a standing player. The feet are at Y 0. The body is from 12 to 24, and the head is from 24 to 32.

- The front is -Z. The right side of the player is **-X** in the file. This is different from a craft.
- Put each cube under one of these bones. The bone moves with the part of the body, and `Wear.Slot` selects which bones show:

| Bone | Part of the body | `Wear.Slot` |
|---|---|---|
| `armorHead` | Head | `head` |
| `armorBody` | Body | `chest` |
| `armorRightArm`, `armorLeftArm` | Arms | `chest` |
| `armorRightLeg`, `armorLeftLeg` | Legs | `legs` |
| `armorRightBoot`, `armorLeftBoot` | Feet | `feet` |

- The pivot of `armorHead` and `armorBody` is `[0, 24, 0]`. The pivot of an arm or a leg is its joint.
- Each other bone can have any name. Put it under one of the eight bones.
- A place for a module is a bone without cubes. Its pivot is the place of the module: `mount_at`, `ears_at`, `pouch_at`.
- The game always shows the plates in the model of a vest, also when the slot is empty.
- For a thin open model (a helmet), write `"Cull": true` in `Model`. The inner sides are then not visible.
- The model of a separate plate has one bone, for example `plate`.

#### Parts that move with the player

A row in `Model.Bones` moves a bone. Its `Drive` reads one of these channels:

| Channel | Value |
|---|---|
| `wearer.right_leg.pitch`, `wearer.left_leg.pitch` | The angle of a leg in degrees |
| `wearer.front_leg.pitch` | The angle of the leg that is in front |
| `wearer.speed` | The speed on the ground in blocks per second |
| `wearer.sprinting` | 0 or 1 |
| `part.<slot>.<tag>` | 1 while the module in this slot has this word in `General.Tags` |

This row lifts a pouch when a leg goes to the front (from `mcsp:plate_carrier`):

```json armor
"Model": {
  "File": "bedrock/scout_carrier.json",
  "Texture": "textures/armor/scout_carrier.png",
  "Bones": [
    {
      "Bone": "pouch_1",
      "Motion": "hinge",
      "Axis": [1, 0, 0],
      "RotationGain": -1,
      "Drive": [{ "Channel": "wearer.front_leg.pitch", "Gain": 0.6 }]
    }
  ]
}
```

#### Modules

A module is a pouch, a headset, night vision and similar parts. A slot is a row of `Wear.Parts`, and each module is one row of its `Options`.

1. Add a bone for the place to the model of the armour. Give its name in `At`.
2. Make the model of the module in its own file. Its first bone is `Model.Bone` of the option.
3. Give this bone the `parent` `armorBody` or `armorHead`. This parent is not in the file.
4. Give this bone the same pivot as the bone in `At`.
5. Write `General.Item`, the item of the module. Write the item in `items/parts`.
6. If more than one armour item uses the module, write the option in `presets/parts` and use `From`.

The model of a module must be in the same pack as the model of the armour item.

The player holds the module with the mouse in the inventory and right-clicks the armour item to put it on.
A right click with an empty mouse removes the last module.

- `Key` of a slot gives a key that changes to the next option, for example to move the night vision down.
- `Use.Parts` of an option adds slots that exist only while the module is on.
- `Model.HideBones` hides bones of the armour while the module is on.
- A module can have an `Eyepiece`: see "Sights and optics".
- `Wear.Hearing` is a headset that decreases loud sounds. Example: `mcsp:airframe`.
- These keys are only for a hand weapon and are an error here: `Spare`, `Rail`, `Holds`, `Use.Aim`, `Use.FirePosition`,
  `Use.FireControl`, `Use.Handling`, `Unload`, `Rest`, `Motion`. `Use.Wall` can have only `Hitbox`.

This slot is from `mcsp:airframe`:

```json armor
"Wear": {
  "Slot": "head",
  "Parts": [
    {
      "Id": "ears",
      "Label": { "en": "Ears", "ru": "Уши" },
      "At": "ears_at",
      "Options": [
        { "From": "mcsp:headset", "Id": "headset" },
        { "From": "mcsp:earpro", "Id": "earpro" }
      ]
    }
  ]
}
```

#### Sounds

| Event | When it occurs | Values for `When` |
|---|---|---|
| `step` | At each step of the player on the ground | `wearer.speed`, `wearer.sprinting` |
| `hit` | A round or a fragment hits this item | `result`: `held`, `perforated` or `ricochet`. `region`: `head` or `torso` |
| `insert`, `inserted` | The player starts to put a plate in, the plate is in | |
| `fit` | A module changes | `part`, `option` and `was`: the slot, the new option and the old option |

`mcsp` has cues for these events: `armor_gear_walk`, `armor_gear_run`, `armor_gear_sprint`, `armor_plate_hit`, `armor_helmet_hit`.

#### Example: a helmet, a vest with one plate, and a pouch

The pack `demo` uses sounds of `mcsp`. So `mcsp` is in `After` and in the `.toml` files.

```json armor
// data/demo/armor/scout_helmet.json
{
  "General": { "Name": "Scout Helmet", "Usage": "Wear it on the head.", "Stack": 1, "Order": 1, "Icon": {} },
  "Type": "vest",
  "Model": { "File": "bedrock/scout_helmet.json", "Texture": "textures/armor/scout_helmet.png", "Cull": true },
  "Body": { "Mass": 1.2 },
  "Wear": { "Slot": "head", "CookOffOnLethal": false },
  "Protection": {
    "Plate": { "Class": 2, "Thickness": 2.5, "Durability": 12, "Ricochet": 55, "Overmatch": 2.5, "Blunt": 0.25, "Region": "head" }
  },
  "Effects": { "Cues": [{ "On": "hit", "From": "mcsp:armor_helmet_hit" }] }
}
```

```json armor
// data/demo/armor/scout_plate.json
{
  "General": {
    "Name": "Scout Plate (Class 4)",
    "Usage": "Put it in the front slot of a Scout Carrier with [{key.mcs.bind.insert_plate}].",
    "Stack": 1,
    "Order": 3
  },
  "Type": "plate",
  "Model": { "File": "bedrock/scout_plate.json", "Texture": "textures/armor/scout_carrier.png" },
  "Body": { "Mass": 2.8 },
  "Wear": { "Slot": "chest", "CookOffOnLethal": false },
  "Protection": { "Plate": { "Class": 4, "Thickness": 9, "Durability": 64, "Ricochet": 90, "Blunt": 0.15 } }
}
```

```json armor
// data/demo/armor/scout_carrier.json
{
  "General": {
    "Name": "Scout Carrier",
    "Usage": "Wear it on the chest. [{key.mcs.bind.insert_plate}] puts a plate in.",
    "Stack": 1,
    "Order": 2,
    "Icon": {}
  },
  "Type": "vest",
  "Model": { "File": "bedrock/scout_carrier.json", "Texture": "textures/armor/scout_carrier.png" },
  "Body": { "Mass": 1.8, "Material": "wool" },
  "Wear": {
    "Slot": "chest",
    "CookOffOnLethal": false,
    "Parts": [
      {
        "Id": "pouch",
        "Label": "Pouch",
        "At": "pouch_at",
        "Options": [
          {
            "Id": "utility",
            "General": { "Label": "Utility Pouch", "Item": "demo:utility_pouch", "Mass": 0.25 },
            "Model": {
              "Bone": "utility_pouch",
              "File": "bedrock/parts/utility_pouch.json",
              "Texture": "textures/armor/scout_carrier.png"
            }
          }
        ]
      }
    ]
  },
  "Protection": {
    "Plates": [
      {
        "Id": "front",
        "Label": "item.demo.scout_carrier.slot.front",
        "Bone": "plate_front",
        "Accepts": ["demo:scout_plate"],
        "Facing": 0,
        "Arc": 100
      }
    ],
    "Insert": { "Duration": 1.5 }
  },
  "Effects": {
    "Cues": [
      { "On": "step", "When": { "wearer.speed": { "Max": 4.5 } }, "From": "mcsp:armor_gear_walk" },
      { "On": "step", "When": { "wearer.speed": { "Min": 4.5 } }, "From": "mcsp:armor_gear_run" },
      { "On": "hit", "When": { "result": "held" }, "From": "mcsp:armor_plate_hit" }
    ]
  }
}
```

The item of the pouch is the example in "Items". The label of the plate slot is a language key. The tooltip shows it in a sentence.
The key with `.short` is the word on a small card:

```json
// assets/demo/lang/en_us.json
{
  "item.demo.scout_carrier.slot.front": "at the front",
  "item.demo.scout_carrier.slot.front.short": "Front"
}
```

The model of the vest has the bones `armorBody` > `carrier_vest`, `plate_front`, `pouch_at`:

```json
// assets/demo/bedrock/scout_carrier.json
{
  "format_version": "1.12.0",
  "minecraft:geometry": [{
    "description": { "identifier": "geometry.scout_carrier", "texture_width": 64, "texture_height": 64 },
    "bones": [
      { "name": "armorBody", "pivot": [0, 24, 0] },
      { "name": "carrier_vest", "parent": "armorBody", "pivot": [0, 18, 0], "cubes": [
        { "origin": [-4.5, 12, -3], "size": [9, 10, 1], "uv": [0, 16] },
        { "origin": [-4.5, 12, 2], "size": [9, 10, 1], "uv": [0, 28] }
      ] },
      { "name": "plate_front", "parent": "armorBody", "pivot": [0, 17, -3.5], "cubes": [
        { "origin": [-3.5, 13, -3.5], "size": [7, 8, 1], "uv": [24, 16] }
      ] },
      { "name": "pouch_at", "parent": "armorBody", "pivot": [-5.5, 13, -1] }
    ]
  }]
}
```

The model of the pouch has a bone with the same pivot as `pouch_at`:

```json
// assets/demo/bedrock/parts/utility_pouch.json
{
  "format_version": "1.12.0",
  "minecraft:geometry": [{
    "description": { "identifier": "geometry.utility_pouch", "texture_width": 64, "texture_height": 64 },
    "bones": [
      { "name": "utility_pouch", "parent": "armorBody", "pivot": [-5.5, 13, -1], "cubes": [
        { "origin": [-7, 11, -2.5], "size": [2, 3, 3], "uv": [0, 44] }
      ] }
    ]
  }]
}
```

The helmet has the bones `armorHead` > `helmet_shell`. The separate plate has one bone, `plate`.

### Winds

A wind is moving air. It moves craft, rounds and particles. A server has no wind until its owner turns it on.

- The setting `windEnabled` in `config/mcs-server.toml`, section `wind`, turns it on.
  The command `/mcs wind enable` does the same.
- `windStrength` multiplies the speed of each wind. `windGusts` multiplies the strength of the gusts.
- `windRounds` lets the wind move rounds. If it is off, each round flies as in still air.
- A dimension with no sky has no wind.
- `/mcs wind` tells the wind that blows. `/mcs wind set <id>` holds one wind. `/mcs wind auto` lets the game select again.
  These commands need permission level 2.
- The change of `/mcs wind set` takes 5 seconds and not `Blend`. If a change runs, that change first ends in 5 seconds.

#### A wind document

One document in `data/<pack>/winds/<id>.json` is one kind of wind. `General.Name` and `Speed` are necessary:

```json winds
// data/demo/winds/valley.json
{
  "General": {"Name": {"en": "Valley wind", "ru": "Долинный ветер"}},
  "Speed": [3, 6]
}
```

`Speed` is `[lowest, highest]` in metres per second, at 10 blocks above the ground. The game takes a value between them.
All other keys have a default: [the reference of winds](pack-format/winds.md).

| Key | Effect |
|---|---|
| `Swell`, `SwellPeriod` | The speed goes slowly up and down |
| `Turn`, `TurnPeriod` | The direction turns slowly to each side |
| `Gusts` | Short, strong parts of the wind. `Strength` is a share of the speed, `Length` is the size in blocks |
| `Growth` | The speed grows with the height above the ground |
| `SlopeScale` | The air goes up in front of a hill and down behind it. A single tree or house is not a hill |
| `Thermals` | Columns of warm air that goes up |
| `Duration` | How long the wind blows, `[lowest, highest]` in seconds |
| `Blend` | How long the change from the wind before takes, in seconds |
| `Weight`, `When` | When the game selects the wind |

A roof and the ground stop the wind, but not for each thing:

| Thing | Under the top block of a column, for example under a roof or in a cave | In the last block above the ground or a floor |
|---|---|---|
| Craft | The wind goes to zero in 3 blocks | The wind goes to zero |
| Particle | The wind goes to zero in 3 blocks | No change |
| Round | No change. A round that starts more than 16 blocks below the ground level has no wind | No change |

#### Thermals

`Thermals` adds columns of air that goes up. Between the columns, the air sinks slowly.
A [glider](#a-glider) can keep or gain height in a column.

```json winds
// data/demo/winds/noon.json
{
  "General": {"Name": "Hot noon"},
  "Speed": [1, 3],
  "Thermals": {"Speed": 3, "Radius": 50, "Spacing": 300, "Top": 200},
  "When": {"rain": {"Max": 0.1}, "hour": {"Min": 10, "Max": 16}}
}
```

`Spacing` must be three times `Radius` or more. If it is less, the pack does not load. If `Thermals` is absent, there are none.

#### When the game selects a wind

The server selects a wind from the documents of all packs.

1. It takes the winds with a `When` that is true and a `Weight` above 0.
2. It selects one of them by chance. A wind with `Weight` 10 comes two times as frequently as a wind with `Weight` 5.
3. The wind blows for a time from `Duration`. It also ends when its `When` stops to be true.
4. The next wind turns 60 degrees from the last one or less.

A change starts 2 seconds after the server selects it, and it takes `Blend` seconds. No change starts before the last one is complete.
If no wind fits, the air becomes still.

`When` is a [condition](#conditions-and-variables) on the facts of the sky. It cannot read the variables of a craft.

| Fact | Values |
|---|---|
| `rain` | 0 (dry) to 1 |
| `thunder` | 0 to 1 |
| `hour` | 0 to 24. 0 is midnight and 12 is noon |
| `dimension` | The id of the dimension, for example `minecraft:overworld` |

`"Weight": 0` is a wind that the game never selects. Only `/mcs wind set <id>` or an add-on holds it.

The engine has the winds `mcs:calm`, `mcs:breeze`, `mcs:fresh`, `mcs:strong` and `mcs:storm`.
To stop one of them, write a [patch](#how-to-change-a-document-of-a-different-pack) in the folder `patches/winds`. The wind stays in the game for commands.

```json
{
  "Target": "mcs:breeze",
  "Weight": 0
}
```

#### Craft in the wind

No craft needs a new key. The effect comes from its mass, drag, surfaces and propellers.
A light craft with much drag shakes more, and a heavy craft shakes less.
A gust lifts the craft, moves it, turns its nose and rolls it in one motion. The control of the craft brings it back.
A small, slow craft feels more small gusts than a large, fast craft.
In a strong wind, a pilot who flies without an autopilot must correct the larger knocks.

- [`Body.Physics.WindScale`](pack-format/platforms.md) multiplies the wind that the craft feels. 0 is no wind. 1 is the real wind.
- A craft that stands on the ground does not feel the wind.
- `Drive.Flight.CruiseSpeed` is a speed through the air. A head wind makes the ground speed smaller, and the craft uses more fuel
  for the same way.
- The autopilot points the nose into the wind and keeps the line of its route.
- A multirotor in the angle mode leans against a steady wind, to 30 degrees at most. A stronger wind carries it away.
  In the acro mode, the craft goes with the wind.

To test a craft:

1. Give the command `/mcs wind enable`, and then `/mcs wind set mcs:fresh`.
2. Fly the craft 10 blocks or more above the ground. Lower down, the ground makes the wind weak.
3. If it shakes too much, first compare its mass and `DragCoefficient` with the real object. Then make `WindScale` smaller.
4. Do the same test with `mcs:storm`.
5. Give the command `/mcs wind auto`, or `/mcs wind disable` to turn the wind off.

Compare `CruiseSpeed` of your aircraft with the winds. In `mcs:storm` (14 to 22 metres per second), a slow light aircraft
makes no way against the wind. It can also lose a third of its height. The Orlan-10 is one example.

#### Rounds in the wind

No round needs a new key. The wind moves each round that has a `Motion.Drop` block, because the block gives its drag.
A slow round with much drag moves more. A side wind of 5 metres per second moves a rifle round 0.5 blocks to the side over 300 blocks.
Over 1000 blocks, it moves the round 7.3 blocks.

- [`Motion.Drop.WindScale`](pack-format/projectiles.md) multiplies the wind that moves the round. 0 is no wind. 1 is the real wind.
- The nose of a round with `AlignStiffness` turns into the flow of the air.
- The wind also moves a guided round. Its guidance corrects the line.
- A round that lies on the ground does not feel the wind.
- The marks of a sight are for still air. The shooter must correct the aim.

A gun with `Weapons.FireControl` measures the wind at the muzzle and turns its aim against the drift.
With `"MeasuresWind": false`, its computer does not know the wind, and the gunner must correct the aim:

```json platforms
{
  "Weapons": {
    "FireControl": [{"Mount": "cannon", "TurretBone": "turret", "GunBone": "gun", "MeasuresWind": false}]
  }
}
```

The wind can be different on the way to the target. So a shot over a long distance can miss also with this computer.

#### Particles in the wind

A particle does not move with the wind unless it has [`WindScale`](pack-format/particles.md). 1 moves it with the air.

```json cues
// data/demo/cues/chimney_smoke.json
{
  "Particles": [
    { "SpawnEveryTick": true, "StartVelocity": [0, 0.1, 0], "Scale": 4, "Lifetime": 4, "IgnoreCollision": true, "WindScale": 1 }
  ]
}
```

Use 1 for smoke and dust, and 0.3 for fire and spray. Do not use it for sparks, flashes, fragments, bubbles and decals.
A particle under water and a particle that lies on a surface do not move with the wind.
Trails do not move with the wind.

#### A wind sock

A wind sock is an [object](#document-types) with two bones. The variables `wind_angle` and `wind_speed` move them.

```
base
  sock_turn        turns about Y. It has no cubes
    sock_lift      the pivot is the mouth of the sock. Model the sock so that it hangs down
```

```json objects
// data/demo/objects/wind_sock.json
{
  "General": {"Name": "Wind sock", "Stack": 8},
  "Model": {
    "File": "bedrock/wind_sock.json",
    "Texture": "textures/entity/wind_sock.png",
    "Bones": [
      {"Bone": "sock_turn", "Motion": "turn", "Axis": [0, 1, 0], "Drive": [{"Channel": "wind_angle"}], "RotationGain": -1},
      {"Bone": "sock_lift", "Motion": "hinge", "Axis": [1, 0, 0], "Drive": [{"Channel": "wind_speed"}], "RotationGain": -4, "Lag": 1}
    ]
  },
  "Body": {"Hull": {"Health": 20}},
  "Use": {"InteractZones": [{"Id": "pole", "Trigger": "hover", "Rows": ["mcs:object_service"]}]}
}
```

- The sock shows the wind from its own front. It points away from the place from which the wind comes.
- `RotationGain` of `sock_lift` is the angle for each metre per second. With -4, the sock is level at 22 metres per second.
- A bone has no upper limit of its angle. A stronger wind turns the sock higher than level.
- Do not put `Lag` on `sock_turn`. The angle goes from 360 to 0, and the sock then turns a full circle.
- Add the collision model `bedrock/collision/wind_sock.json` with the bone `pole_interact`, the place that the player points at.

### Vehicles (platforms)

A craft is one document in `platforms`, a drawn model and a collision model.
Keys: [platforms.md](pack-format/platforms.md). A small full document for each kind: [crafts/README.md](#how-to-make-a-craft-a-weapon-or-a-mine).

This section tells how the parts of the document work together.

#### The document

| Block | Content |
|---|---|
| `General` | The name, the item, the place in the creative tab |
| `Model` | The drawn model, the texture, the parts that move |
| `Body` | The collision model, the masses, the armour, the health, the water |
| `Drive` | The type of the craft, the engine, the wheels, the wings, the controls |
| `Crew` | The seats, the cameras, the hand weapon |
| `Link` | The radio link, the route, the map |
| `Weapons` | The mounts, the ammunition belts, the fire control |
| `Use` | The places and the menus on the craft, the keys |
| `Effects` | The cues and the variables |

`Drive.Type` gives the kind of the craft:

| Craft | `Drive.Type` | It needs |
|---|---|---|
| Wheeled vehicle | `ground` | `Drive.Gear.Wheels`, one drive of the type `wheel` for each driven wheel |
| Tracked vehicle | `ground` | `Drive.Gear.Wheels` and `Belts`, two drives of the type `track` |
| Multirotor drone | `multirotor` (the default) | One unit with one propeller for each motor |
| Aircraft with wings | `wing` | `Drive.Surfaces`, one engine or more |
| Helicopter | `helicopter` | Two units: the main rotor first, then the tail rotor |

A launcher or a turret at a fixed place is an object: [objects.md](pack-format/objects.md).
It has the same blocks, without `Drive`. Examples: `fpvdrones:ramp`, `fpvdrones:skynex`.

A launcher has the function `launch` in `Use.Functions`, and a place with the row `mcs:object_service`.
With this row, a player puts a craft from the inventory on the launcher. `Accepts` has the ids of the crafts that it takes.
A craft with the Guidance `pilot_only` starts when its pilot gives throttle. All other crafts start when a player gives them a route on the map.
A craft with no fuel or an empty battery does not start.

A vehicle without a battery needs `"Crew": {"Session": {"RequiresPower": false}}`. Without this key, a player cannot enter it.

If a craft with a remote seat is destroyed, its session ends at once. `Crew.Session.OnDestroyed` sets what the player sees.
With `"hold"`, the last picture stays until the player leaves the view. With `"exit"`, the view closes. The default is `"hold"`.
Use `"exit"` for a ground vehicle, as in `fpvdrones:uran9`.

#### The two models

The drawn model shows the craft. The collision model gives the shape, the mass and the damage.
If `Body.Collision.Model` is absent, the game uses the file with the name of the drawn model in the folder `collision`:
`bedrock/tank.json` uses `bedrock/collision/tank.json`.
A round with a collision model flies as a body. Its collision model must have a box in the bone `collision`. If not, the load fails.

The bones of a small tank in the drawn model:

```
hull
  turret                    the pivot is the centre of the turret ring
    gun                     the pivot is the axis on which the gun moves up and down
      barrel
        firepos             no cubes: the muzzle
      camera                no cubes: the eye of the commander
    seat_commander          no cubes: the hip of the commander
  exit_commander            no cubes: the feet after the exit
  engine                    no cubes: the place of the smoke
  wheel_left
    sprocket_left           the pivot is the centre of the wheel
    wheel_left1 ...
    idler_left
    track_line_left         one link of the track
  wheel_right               the same parts
```

The bones in the collision model:

```
collision                   the boxes of the hull
  turret
    gun
      barrel
    hatch_interact          the place "hatch"
  wheel_left
    sprocket_left, wheel_left1 ..., idler_left
  wheel_right
  rear_interact             the place "rear"
```

- A part that moves, has health or has its own armour needs a bone of the same name in the two models.
- The pivot of a wheel must be the centre of its cubes. If it is more than 0.5 pixels away, the craft loads without wheels.
  The log gives the reason.
- Give a wheel `Tyre`, or one shape in the collision model. Without `Tyre`, each shape gets the full spring, and the craft stands too high.
- Keep the box of a place away from other boxes. If not, the mark of the place blinks.
- F3+B shows the collision boxes and the places in the game.
- A texture `<name>_damaged.png` beside the usual texture shows a destroyed craft.

#### Mass, armour and health

Each row of `Body.Collision.Groups` describes one part. A group with `"Bones": []` is the rest of the hull.

- `Mass` is the mass of the part. The mass of the craft is the sum of all groups. Give each wheel its mass.
- `Health` gives the part its own health. `Damage` is the share of this damage that the hull also takes.
- `Body.Hull` is the health of the hull. At 0 the craft does not obey the controls, and it stays in the world.
- An engine can take damage: write `Module` in `Drive.Propulsion.Units[]` with the id of a group.
- A player in a seat with `Group` takes a hit only through this group.
  If the door of a seat with `Visible` true comes off, a hit can also go directly to the player: [Parts that come off](#parts-that-come-off).

`Body.Hull.BlastResistance` protects the hull from high explosive. It is a mass of explosive in kilograms.
A charge of this mass does one half of its damage to the hull.

```json platforms
"Body": {"Hull": {"Health": 2200, "BlastResistance": 8}}
```

- The hull takes the share W / (W + R) of the damage. W is the `ChargeMass` of the round. R is `BlastResistance`.
- With 8 kg, a mine of 7.5 kg does 48 % of its damage to the hull.
- A damage that a part passes to the hull decreases in the same way.
- It works only for a round with `Blast.ArmorClass` or `Thermobaric.ArmorClass`: [Magazine and round](#magazine-and-round).
- It does not change the damage to parts.
- For a charge that lies in the world, for example a mine, it also decreases the damage of the fragments and of the jet.
- If the `ChargeMass` of such a charge is not more than `BlastResistance`, the charge does no damage to the crew.
- Charges that explode together count as one charge with the sum of their masses. The heaviest one decides if it is such a charge.
- It does not change bullets. It does not change the fragments or the jet of a round or a drone that hits the vehicle.
- If the key is absent, it is 0, and the hull takes all of the damage.

`Armor` is an armour class. A round damages a part only if `Rules.ArmorClass` of the round has the same level or a higher level.
A round without this key has `mcs:open`, so it damages only parts without armour. The bundled rifle rounds are such rounds.
The engine has these classes. A pack can add its own in `presets/armor`:

| Class | Level | A part of this class stops |
|---|---|---|
| `mcs:open` | 0 | Nothing |
| `mcs:light` | 1 | Rifle rounds |
| `mcs:ifv` | 2 | 12.7 mm rounds |
| `mcs:mbt` | 3 | All rounds that are not anti-tank rounds |

`Body.Water.Density` is the density of the craft when it is full of water. Steel is 7850. Without this key, the craft floats.

#### Engine and drive

`Drive.Propulsion` has the stores (fuel tanks and batteries) and the units. A unit is one engine, its gearbox and what it turns.
Each of the three can be a block, or the id of a file in `engines`, `gearboxes` or `propulsors`.

- `Drives` of a unit names the drives of the wheels or the tracks: `Drive.Gear.Drives[].Id`.
- `Axis` of a drive is the direction of the push. `[0, 0, -1]` is to the front, `[0, 1, 0]` is up.
- `RotorTransmission` connects the two rotors of a helicopter. A rotor needs `Collective`.
- Start from the engine of a similar craft with `From`. Its sound comes with it.

For a ground vehicle, copy `Drive.Control` from the walkthrough. It connects the keys A and D to the steering.

#### Who controls the craft

| `Link.Guidance` | The craft |
|---|---|
| `autonomous` | It flies to its target with no player and no route |
| `waypoint` | A player plans its route on the map, also during the flight. No player flies it manually. This is the default |
| `pilotable` | As `waypoint`, and a player can also control it manually. A vehicle with a driver uses this value |
| `pilot_only` | Only a player flies it. It has no route and no autopilot: [An FPV drone with a wing](#an-fpv-drone-with-a-wing) |

`Link.Autonomy` tells what the craft does when no player controls it. `Link.Failsafe` tells what it does when it loses its link.

#### Wheels and tracks

- `Suspension.Style` is `rigid`, `slider` (up and down) or `arm`. A `slider` has `Travel` in pixels, an `arm` in degrees.
- To find a start value for `Spring` of a `slider`, divide the weight on the wheel in newtons by the compression in metres.
- `Steering` is `ackermann` (the wheels turn), `skid` (the tracks have different speeds) or `clutch_brake` (one track brakes).
- `ackermann` needs one wheel or more without `Steer`.
- `Tyre` makes a tyre with air. A round can make a hole in it.
- `AntiRoll` connects two wheels and decreases the roll of the hull.
- `BridgesSteps` lets a vehicle drive up blocks. Its limit is `MaxStep`.
- `Upright` turns a tilted vehicle back onto its wheels, for example after a bump or a jump.
  It does not help a vehicle that a strong hit threw, until this vehicle is at rest.

For a track, `Belts[].Wheels` gives the wheels in the order of the track. Start with the rear wheel. Then give the road wheels,
the front wheel and the return rollers. Each of these wheels is also a row in `Wheels`.
A wheel of a track cannot have `Tyre` or `LateralFriction`.
`LinkBone` is one link. The game draws it again and again along the track.

#### Aircraft

Each row of `Drive.Surfaces` is a wing or a part of the tail.

- `At` is the centre of the lift, in pixels. **Its X has the same sign as the X in the model file**, so `wing_left` has a negative X.
- `Controls` gives the channels that move the surface: `roll`, `pitch`, `yaw`. The two wings have opposite signs of `Gain` for `roll`.
  The wing with the negative X has the negative `Gain`.
- `Bone` is the collision bone of the surface. If the bone breaks off, the lift goes away.
- `Drive.Flight` is the autopilot: the speed, the climb, the turn and the landing.
- A wing with its engine off glides. A wing with no engine is [a glider](#a-glider).
- For a helicopter, copy the blocks `Stick`, `Lever` and `Helicopter` of `Drive.Control` from `breakline:uh60`.

#### Seats

A craft has a maximum of 9 seats. A craft without `Crew.Seats` has one remote seat, `operator`.

- A seat in the craft needs `Bone`. The pivot of this bone is the hip of the player, 12 pixels above the feet.
- Put the bone of `Exit` in a free place, 6 pixels or more from the hull.
- `Interact` names the places at which a player gets in.
- One seat has `Drive`. `Mounts` gives the weapons of a seat, and `Lay` gives the bones that the player aims.
- `Eye` tells whose eye the player uses:
  - `"own"`: the usual camera, for example on the deck of a tank.
  - `"head"`: the head of the player in the pose of the seat, for example in a car.
  - `"cockpit"`: the camera of the seat stands at the head of the player, for example a pilot in a cockpit.
  - `"craft"` (the default): a sight or a camera. The player sees a picture and not the world.
- Worn night vision works with `own`, `head` and `cockpit`. It does not work with `craft` or on a remote seat.
- `"Visible": true` shows the player to other players.
- `"Enclosed": true` makes the sounds from outside quieter. `ExitOpens` is the mechanism of the door that opens at the exit.
- If that door comes off, the seat does not cover its player: [Parts that come off](#parts-that-come-off).
- From an `Enclosed` seat in first person, the player sees no particles in the cabin. The cabin is each piece of a `Cover`
  group that holds the head of a crew member, and a small box around each `Enclosed` seat. A particle outside stays in view.
- `Camera` gives a seat its own camera, for example a sight: `"Camera": { "Bone": "sight" }`.

To draw a player in a pose, put the bones `seat_<seat>_head`, `_body`, `_left_arm` and so on below the seat bone.
`Limbs` puts the hands and the feet on the controls. `mcs:wheel` holds the bones `wheel_grip_left` and `wheel_grip_right`:

```json platforms
"Crew": {
  "Seats": [
    {
      "Id": "driver",
      "Bone": "seat_driver",
      "Exit": "exit_right",
      "Interact": "door_right",
      "Label": { "en": "Driver" },
      "Drive": true,
      "Visible": true,
      "Limbs": { "From": "mcs:wheel", "Holds": { "right_leg": { "Bone": "pedal_gas" } } }
    }
  ]
}
```

#### Parts that move

A row of `Model.Bones` moves one bone and all bones below it. `Motion` gives the type of the movement:

| `Motion` | Use | Angle from |
|---|---|---|
| `turn` | A rotor, a steering wheel | `Drive` |
| `hinge` | A flap, a pedal, a lever | `Drive` |
| `shake` | A part that vibrates | `Drive` |
| `joint` | A turret, a gun, a door with its own body | The physics (`Joint`) |
| `keyed` | A door or a hatch | A mechanism |
| `swing` | An antenna, a bag, a mud flap | The movement of the craft (`Swing`) |

`Bone` can also be a list. Each bone of the list then has the same row, for example all road wheels of a tank.

If `Model.Bones` is absent, the game moves the standard bones of an aircraft: `rotor`, `engine` and the four `aileron` bones.
An empty list moves nothing. Use it for a vehicle that has no such parts.

`Drive` is a list of channels. The game multiplies each value by `Gain`, adds them, and multiplies the sum by `RotationGain`.
A channel is a number variable, or one of these:

| Channel | Value |
|---|---|
| `rotor_angle`, `rotor_angle_1`, `rotor_angle_2`, `rotor_angle_3` | The angle of the rotor of unit 1, 2, 3 and 4 in degrees |
| `rotor_run` | The speed of the rotor, 0 to 1 |
| `elevon_pitch`, `elevon_roll`, `rudder` | The controls of an aircraft, -1 to 1 |

##### Doors and hatches

A door has six parts. All of them have the same name:

1. The bone `door_left` in the two models.
2. A row in `Model.Bones` with `"Motion": "keyed"`.
3. A mechanism with its states.
4. A collision group with `"Keyed": true`.
5. The bone `door_left_interact` below `door_left` in the collision model. It has the box of the place.
   Without it, the load gives the error "zone 'door_left' has no box".
6. A place in `Use.InteractZones`. An action with a key is optional.

```json platforms
{
  "Model": {
    "Bones": [{ "Bone": "door_left", "Motion": "keyed", "Drive": [], "Axis": [0, 1, 0] }],
    "Mechanisms": [
      {
        "Id": "door_left",
        "States": { "shut": 0, "open": 1 },
        "Duration": 0.7,
        "Operate": "anyone",
        "Aperture": 1,
        "Keys": { "door_left": { "At": [0, 1], "Angle": [0, 75], "Ease": "smooth" } },
        "Triggers": [{ "When": { "zone": "door_left" }, "State": "next" }]
      }
    ]
  },
  "Body": { "Collision": { "Groups": [{ "Id": "door_left", "Bones": ["door_left"], "Keyed": true }] } },
  "Use": {
    "InteractZones": [{ "Id": "door_left", "Trigger": "hover", "Rows": ["mcs:mechanism"] }],
    "Actions": [
      {
        "Id": "door_left",
        "Key": "key.keyboard.o",
        "Label": { "en": "Right door" },
        "Press": "press",
        "Do": [{ "Set": { "mech.door_left": "next" } }]
      }
    ]
  }
}
```

A seat can use an action only if `Actions` of the seat has its id.
The front of the model is -Z, and `left` is -X. The left side of the driver is +X.
So `door_left` is on the right side of the driver, and its label is "Right door".

##### Lamps

A lamp is a variable, an action and a cue with `While`:

```json platforms
{
  "Effects": {
    "Variables": { "lights": { "ValueKind": "state", "Values": ["off", "low", "high"], "Initial": "off", "Save": false } },
    "Cues": [
      { "While": { "lights": "low" }, "From": "mcs:headlight_low", "Bone": ["lamp_left", "lamp_right"] },
      { "While": { "lights": "high" }, "From": "mcs:headlight_high", "Bone": ["lamp_left", "lamp_right"] },
      { "While": { "braking": true }, "From": "mcs:brake_light", "Bone": ["stop_left", "stop_right"] }
    ]
  },
  "Use": {
    "Actions": [
      {
        "Id": "lights",
        "Key": "key.keyboard.l",
        "Label": { "en": "Lights" },
        "Press": "press",
        "Do": [{ "Set": { "lights": "next" } }]
      }
    ]
  }
}
```

The cue has the block `Light` with the colour, the distance and the angle. To change a value, write `Light` with this key in your row.

##### The horn

`Drive.Class` gives a vehicle the horn of its class. The game has the classes `mcs:car`, `mcs:suv`, `mcs:truck` and `mcs:tank`.
The player holds the key B, and the horn sounds until he releases it.

```json platforms
{
  "Drive": { "Class": "mcs:truck" }
}
```

- The seats that hold a wheel (`Limbs.Rim`) have the horn. The hand of the player pushes the middle of the wheel.
  If no seat holds a wheel, the seat that drives has the horn.
- A driver who looks through a sight must first change to the view from the cab, if the seat has such a key.
- For a different sound, write the id of a cue in `Effects.Horn`. The game also has `mcs:horn_air`. The value `""` is no horn.
- For a different key, write your own action with the `Id` `horn` and `"Do": [{ "Set": { "horn": true } }]`.
- For your own class, make `data/<pack>/presets/classes/<id>.json` with `Horn`.

The cue of a horn has a layer that repeats and a layer with `"Play": "stop"` for the end. The first sample must have no seam.
`Needs` of an action is the id of a different action: the key works only while that action is on.
`MinDuration` of an action with `"Press": "hold"` is the shortest time that it stays on after a quick press.

##### Parts that come off

To make a door, a wheel, a hood or a box come off the vehicle, change its row in `Model.Bones`:

1. Write `"Body": true`. The part is then a body of its own.
2. Write what holds the part on the vehicle:

   | Part | Mount |
   |---|---|
   | Door | `"Motion": "joint"` and the `Joint` that turns it |
   | Part that does not move, for example a hood | `"Motion": "joint"` and `"Joint": {"Style": "fixed"}` |
   | Wheel | `"Motion": "gear"` and no `Joint`, because `Drive.Gear` holds it |
   | Track | `"Motion": "gear"` and no `Body`: [A track that tears](#a-track-that-tears) |

3. Write the reason in `Detach`. A part can have more than one.

   | Key of `Detach` | The part comes off when |
   |---|---|
   | `BlastImpulse` | An explosion gives it more than this impulse, in newton-seconds |
   | `ImpactImpulse` | A blow of another craft gives it more than this impulse, in newton-seconds. A wheel cannot have this key |
   | `ShockForce` | A crash loads its joint with more than this force, in newtons. A wheel cannot have this key |
   | `Lost` | It has no health left |

   Write `MaxThrowSpeed` for a heavy part that must fall beside the vehicle and not fly. It is the greatest speed that an
   explosion gives the part, in blocks per second. The vehicle takes the rest of the push.
4. Write `Fade`. It removes the part from the world. The time `Delay` starts when the part touches the ground.
5. Give the part a `Mass` in its collision group.
   A door also needs pieces in the collision model. A wheel that is off has the shape of its bone in the collision model.
   Without this bone, it is a cylinder with the sizes from `Drive.Gear.Wheels`.

This truck is the bundled Ural with one wheel that comes off:

```json
// data/demo/platforms/my_truck.json
{
  "From": "mcsp:ural4320",
  "Model": {
    "Bones": [
      "...",                                         // keep the rows of the Ural
      {
        "Bone": "wheel_left1", "Motion": "gear", "Drive": [], "Body": true,
        "Detach": { "BlastImpulse": 3000 },          // newton-seconds
        "Fade": { "Delay": 60, "Duration": 10 }      // seconds
      }
    ]
  }
}
```

The row of a door:

```json
{
  "Bone": "door_left", "Motion": "joint", "Drive": [], "Body": true,
  "Joint": { "Style": "revolute", "Axis": [0, 1, 0], "MinAngle": 0, "MaxAngle": 95 },
  "Detach": { "BlastImpulse": 900, "ImpactImpulse": 1500 },
  "Fade": { "Delay": 60, "Duration": 10 }
}
```

- `With` in `Detach` is a list of other parts that come off together with this one. Each of them has its own `Detach`.
- The game stops with an error if `Detach` has no reason, or if its row has no `Body`. Only the row of a track has no `Body`.
- A wheel with `Lost` needs a `Tyre` in `Drive.Gear.Wheels`, because the tyre has the health.
- `Hull.Regeneration` repairs the part while it is on the vehicle. It does not repair a part with `Lost` or a part that came off.
- A player puts a part that came off back with a wrench, if you give it a place: [Repair from outside](#repair-from-outside).

A part that came off is a real body, but it stays a part of its vehicle:

- It goes away when the vehicle goes away.
- The world does not save its place. A part with `Fade` that lies on the ground is gone after you load the world again.
  A part without `Fade` starts loose at its place on the vehicle. So write `Fade` for each part.
- A player cannot pick it up.
- A round that hits it does not damage the vehicle.

While a door is off:

- The places (`Use.InteractZones`) on the door are gone.
- If all parts that a mechanism moves are off, the mechanism reads as its open state. It takes no command.
- If `ExitOpens` of a seat names this mechanism, the seat does not cover its player.
  The player hears a round that goes by. In a seat with `Visible` true, the player also has an own hitbox.
- The `Group` of this seat continues to give the player the hits that go through the hull.

A player always needs some rows, for example for rounds and fuel. Do not put them only on a place of a door.
Put them on a place of the hull too.
`Load` of a mount point can name a place on a door. If that door is off, the point loads at each place with the row `mcs:magazine`.

`BlastImpulse` works only for an explosion with `ChargeMass`, because only this explosion has a [blast wave](#the-blast-wave).
An explosion loads a mount in two ways:

- It pushes the part. A wall or the hull stops the push.
- It throws the vehicle, and the mount must pull the part along. So a mine below the hull can also tear off a door.

The part flies as a real body. A part with a small mass flies faster. A strong mount takes energy, so the part leaves with less speed.
The vehicle gets the rest of the push.

To find `BlastImpulse`, start with these values. They are estimates for one TM-62 with 7.5 kg:

| Part | Mass | `BlastImpulse` | Result |
|---|---|---|---|
| Door of an armoured vehicle | 250 kg | 900 | Comes off from a mine beside the door, or from a buried mine |
| Wheel of a truck | 300 kg | 3000 | Comes off from a mine below the wheel |
| Road wheel of a tank | 180 kg | 12000 | Comes off from a mine below the wheel. The wheels beside it stay on |
| Track of a tank | One link | 4000 | Tears above the mine. It loses 3 to 6 links with the wheel |

A greater value makes the mount stronger. If a mine must not break off the part, do not write the key.
A vehicle without a wheel stands on its hub at that corner. The wheel does not come back by itself.

`ImpactImpulse` works only for a blow of another craft. A block does not break a part off.
Without the key, a blow does not break the part off.

The load of a blow is `v × m × M / (m + M)`, in newton-seconds:

- `v` is the closing speed of the two crafts, in m/s. A door gets the full speed, also when the hull beside it is hit first.
- `m` is the mass of the part, in kg.
- `M` is the mass of the other craft, in kg.

A light part needs a small value. If the other craft is much heavier than the part, its mass has little effect.

To find `ImpactImpulse`, start with these values. The values are estimates, and the speeds are calculated:

| Part | Mass | `ImpactImpulse` | Comes off above this speed, against 2.5 t |
|---|---|---|---|
| Door of an armoured vehicle | 250 kg | 1500 | 6.6 m/s |
| Door of a truck | 45 kg | 250 | 5.7 m/s |
| Tailgate of a truck | 80 kg | 400 | 5.2 m/s |

Against 8 t, the door of 250 kg comes off above 6.2 m/s.

A blow does not break a part off in these conditions:

- The server setting `craftCollisionDamage` is off.
- The server setting `craftAllyContact` is `SPARE`, and the other craft is an ally.

##### A track that tears

To let a mine tear the tracks of a tracked vehicle and take its road wheels off, add two rows to `Model.Bones`.
This vehicle is the bundled Uran-9 with these rows:

```json
// data/demo/platforms/my_tank.json
{
  "From": "fpvdrones:uran9",
  "Model": {
    "Bones": [
      "...",                                         // keep the rows of the Uran-9
      {
        "Bone": ["track_line_left", "track_line_right"], "Motion": "gear", "Drive": [],
        "Detach": { "BlastImpulse": 4000 }           // newton-seconds, on one link
      },
      {
        "Bone": ["wheel_left1", "wheel_left2", "wheel_left3", "wheel_left4", "wheel_left5", "wheel_left6",
          "wheel_right1", "wheel_right2", "wheel_right3", "wheel_right4", "wheel_right5", "wheel_right6"],
        "Motion": "gear", "Drive": [], "Body": true,
        "Detach": {
          "BlastImpulse": 12000,                     // newton-seconds
          "MaxThrowSpeed": 3.5,                      // blocks per second
          "Bend": { "Impulse": 800, "MaxAngle": 25 } // newton-seconds, degrees
        },
        "Fade": { "Delay": 60, "Duration": 10 }      // seconds
      }
    ]
  }
}
```

1. Write the row of the tracks. `Bone` has the `LinkBone` of each track in `Drive.Gear.Belts`. Its `Detach` has only `BlastImpulse`.
   The row has no `Body` and no `Fade`.
2. Write the row of the road wheels. `Bone` has each wheel that can come off. If only the tracks must tear, do not write this row.
3. Give each wheel a `Mass` in its collision group.
4. Write `Bend` if a weaker push must leave a wheel bent. The bend starts at `Impulse`. It must be less than `BlastImpulse`.
   Without `Bend`, each wheel that stays on is straight.
5. Write `MaxThrowSpeed` if a heavy wheel must fall beside the vehicle and not fly away. With 3.5, a wheel of a tank falls 3 to 5 blocks away.
   A light vehicle jumps on the mine and takes the wheel up with it, so write less.
   The wheel goes out along its axle. A skirt in front of it does not hold it.

[Parts that come off](#parts-that-come-off) has values to start with. A small `BlastImpulse` on a track makes a longer gap.

The place and the charge of the mine decide which links and which wheels break. A track tears one time:

- A vehicle that stands keeps the track on its wheels, with a gap above the mine.
- A vehicle that rolls leaves the track behind it on the ground. The track goes away with the vehicle.
- The side with the torn track has no drive, so the vehicle turns to that side.

The load stops with an error in these conditions:

- The `Bone` of a track is not the `LinkBone` of a track, or the `Bone` of a wheel is not a wheel of `Drive.Gear`.
- A wheel of a track has a row, but its track has no row.

These things do not occur:

- A torn track pushes nothing, and a player cannot stand on it. It has no `Fade`.
- A bent wheel changes only the picture, not the ride. It stays bent.
- Damage alone does not tear a track. A track with no health left stays on the vehicle and drags.

##### A burning wreck

The cue set `mcsp:wreck` makes the fire and the smoke of a destroyed vehicle. It needs the bone `engine` and this mechanism.
`Duration` is the time in which the wreck burns, in seconds.

```json platforms
{
  "Model": {
    "Mechanisms": [
      {
        "Id": "wreck",
        "States": { "intact": 0, "burnt": 1 },
        "Duration": 70,
        "Triggers": [{ "When": { "hull_hp": { "Max": 0 } }, "State": "burnt", "Else": "intact" }]
      }
    ]
  },
  "Effects": { "Cues": [{ "Set": { "From": "mcsp:wreck" } }] }
}
```

#### Weapons on a craft

A mount is one weapon: `Weapons.Mounts[]`. Its rounds are documents in `projectiles`.

- `Points` gives the muzzles. `Attach.Bone` is the bone of the round, and `FirePosition` is the bone of the muzzle.
- `Launch.Energy` in joules gives the speed of the round: the square root of (2 x energy / mass).
- `Release` tells which computer releases the round. Use `operator` for a gun that a player aims, and `client` for a bomb of a drone.
- A loaded round with a collision model is a part of the body of the craft. Its place is `Attach.Offset` only, and the bone does not move it.
  For a round of a belt or a magazine on a vehicle, write `"Body": { "Collision": { "Enabled": false } }` in the round.
  Without it, the shape of the round stands at the zero point of the model, below the hull, and it lifts the vehicle.
- `Magazine` is the number of rounds. `Load` is the place at which a player loads it, with the row `mcs:magazine`.
- `Weapons.Supply` gives the rounds back after some time. It needs no item.
- `Mounts` of a seat gives its player the weapon. A left click fires the weapon. The reload key loads the selected weapon with the rounds
  that the player carries.
- `Weapons.FireControl` lets a player select the weapon with the key V. It also lets the map give a fire order.
  Write one row for each gun of the gunner. If a gun has no row, the gunner cannot select it.
- A round can have a different look or different data on this craft only: [Change a present part](#change-a-present-part).
- `Model` of a mount is the block `Model` of a part, for example the spool of `fpvdrones:fpv_fiber`. `Attach` gives its place.
- `Installable`, `InstallItem` and `Groups` make a rocket pod that a player puts on. Example: `fpvdrones:fp1`.
  Give the zone of the pod the rows `mcs:magazine` and `mcs:mount_group`. Then the player loads all tubes in one window.
- Do not put the box of one zone fully in the box of a different zone. The player cannot select the inner zone.

A turret is two `joint` rows with `Body`: `turret` turns on Y, `gun` turns on X. The seat names them in `Lay`.
Copy the block `Joint` from a bundled craft. Then multiply `MaxTorque`, `Stiffness` and `Damping` by the ratio of the inertias.
The inertia of a turret is approximately mass x radius x radius / 2. `mcsp:typhoon30` has a small turret of 1500 kg, and `mcsp:leopard2a6` a large one.
The [tracked vehicle](#tracked-vehicle) has a full example.

A round is a small document. Keys: [projectiles.md](pack-format/projectiles.md).
Start from a round of the same type in `mcsp`, `fpvdrones` or `ww2`, and change `General`, `Body.Mass` and `Rules`.

#### Places and menus

A row of `Use.InteractZones` is a place on the craft. The player looks at it and sees a menu.

- The box of the place is the collision bone `<Bone>_interact`, or the collision bone `<Bone>`. If `Bone` is absent, it is the id.
- `Rows` is the menu. Use a preset of the engine, or write a row.
- A place in `Interact` of a seat gets a row to get in. You do not write this row.

| Preset | What the player can do |
|---|---|
| `mcs:battery`, `mcs:fuel` | Install or remove a battery, fill the tank |
| `mcs:magazine`, `mcs:rounds`, `mcs:pod`, `mcs:mount_group`, `mcs:mount_point` | Load rounds, install a weapon |
| `mcs:remote`, `mcs:goggles`, `mcs:planner` | Connect a remote or goggles, open the route planner |
| `mcs:mechanism`, `mcs:lock`, `mcs:radio`, `mcs:switch`, `mcs:engine` | Move a door, lock the craft, use a control in the cab |
| `mcs:propeller`, `mcs:camo`, `mcs:tow_hook` | Change a propeller or the paint, connect a tow chain |
| `mcs:object_service` | Put a craft on a launcher. With a wrench: anchor, free, repair or pick up the object |
| `mcs:object_tools`, `mcs:object_repair` | The two parts of `mcs:object_service`: all rows without the repair, and the repair alone |
| `mcsp:repair_wheel`, `mcsp:repair_track`, `mcsp:repair_turret`, `mcsp:repair_door`, `mcsp:repair_object` | `mcs:repair` with the time and [the sounds](#the-sounds-of-an-action) for this part |
| `mcs:repair` | Repair the part of the place with a wrench: [Repair from outside](#repair-from-outside) |
| `mcs:pickup`, `mcs:pickup_wrench` | Pick the craft up, with the hand or with a wrench |
| `mcs:charge_service`, `mcs:charge_cord` | Set the detonator of a [charge](#mines-and-charges), bury it, brush it, pick it up. Tie and cut a cord |
| `mcs:jammer_switch` | Switch [the jammer](#a-jammer-on-a-craft) on and off |

`Weapons.Attack` is the left click and `Use.Rules` is the right click on the craft. `["mcs:attack_wrench"]` lets only a wrench pick the craft up.

Two keys of a row give time and sound:

| Key | Description |
|---|---|
| `Hold` | Seconds, 0 to 60, absent 0. The player holds the interact key and looks at the place. Then the row runs |
| `Mark` | A name. When the row starts, the cues with `"On": "mark"` and this name play for the players who see the craft or the object |

A row on an item in a slot does not wait. A row with `Hold` cannot have `Hits` or `Stations`, and it cannot be in a cockpit.
The effect `{"mark": {"Name": "<name>"}}` in `Does` sends a mark when the row is done. An object sends the mark `place` when a player puts it down.

```json
"Effects": {
  "Cues": [
    { "On": "mark", "When": { "name": "place" }, "Sound": { "Loudness": 60, "Sample": "demo:mine/place_0" } }
  ]
}
```

#### Repair from outside

To let a player repair a wheel, a track, a door or a turret from outside, add a place for the part in `Use.InteractZones`:

```json
{ "Id": "wheel", "Label": {"en": "Road wheel", "ru": "Каток"}, "Home": true, "Outline": true,
  "Bone": ["wheel_left1", "wheel_left2", "wheel_right1", "wheel_right2"],
  "Rows": [ { "From": "mcs:repair", "Hold": 6 } ] },
{ "Id": "track", "Label": {"en": "Track", "ru": "Гусеница"}, "Home": true, "Outline": true,
  "Bone": ["track_line_left", "track_line_right"],
  "Rows": [ { "From": "mcs:repair", "Hold": 10 } ] }
```

- `Bone` can be a list. The game makes one place for each bone. The id of each place is the `Id`, `_` and the bone: `wheel_wheel_left1`.
- `Home` keeps the place where the part belongs, also while the part is off. The bone must be a wheel, the link bone of a track, or a bone
  with its own row in `Model.Bones` and a collision. The game stops with an error for a different bone.
- `Outline` draws the white line. If the part is off, only the line shows. The line of a track goes round all of its wheels.
  The line goes round the pixels that show. It does not go round a clear pixel of the texture.
- `From` takes the one row of a preset. Each key that you write replaces the key of that row. `null` removes a key.

`mcs:repair` shows its row only while the part does not work. The player has a wrench, the craft stands, and one repair makes the part whole.
A track waits for its wheels: while a wheel of the track is off, the row is grey.
A craft with no health shows no repair row for its parts.

If a place that is empty lies before a seat or a door, the seat has priority. With the wrench in the hand, the repair has priority.

These variables tell the state of the part of the place. Use them in `When`, `Ready` and `Header`:

| Variable | Value |
|---|---|
| `zone.part` | `on`, `bent` (a wheel), `broken` (no health, or a tyre with a hole), `off` |
| `zone.health` | 0 to 1 |
| `zone.wheels_on` | `false` while a track has a wheel that is off |

The effect `repair` makes the part of its place whole. Its keys are optional:

```json
{ "Effect": "repair", "Health": 0.25, "Item": "minecraft:iron_ingot", "Amount": 2 }
```

- `Health` is the share of the full health that one use gives. If it is absent, the part is whole after one use.
- `Item` and `Amount` are the price. If they are absent, the repair costs nothing and the wrench stays.
- For the hull of an object, the price without these keys is `Use.Repair` of the object. One use takes as many items as the health needs.
- A repair also makes a bent wheel straight and fills a tyre.

#### The sounds of an action

To give an action its own sounds, write `Cues` in its row. Each moment takes the id of a cue in `data/<pack>/cues/`:

```json
{ "From": "mcs:repair", "Hold": 10,
  "Cues": {
    "Start": "mcsp:repair_start",
    "Hold": "mcsp:repair_track_work",
    "Stop": "mcsp:repair_stop",
    "Done": "mcsp:repair_track_done"
  } }
```

| Moment | When it plays |
|---|---|
| `Start` | The player starts to hold the key |
| `Hold` | A loop, while the player holds the key |
| `Stop` | The player lets go of the key too soon |
| `Done` | The action is done |

- Each moment is optional. A moment can also be a list of cues, or a cue block with its own keys.
- `Hold` and `Stop` need the key `Hold` of the row.
- `Delay` in the cue of `Hold` makes the full cue wait. Use it if the sound of `Start` must end first.
- `Cues` do not work on a weapon that a player holds. A row on an item in the inventory plays nothing.
- A cue can have particles too, for example sparks.
- The sound comes from the place of the part. All players near it hear it.

`mcsp` has a row preset for each type of part, with its time and its sounds: `mcsp:repair_wheel`, `mcsp:repair_track`, `mcsp:repair_turret` and
`mcsp:repair_door`. A vehicle names the preset: `"Rows": ["mcsp:repair_track"]`. To change one sound on one vehicle, write only this moment:

```json
"Rows": [ { "From": "mcsp:repair_track", "Cues": { "Done": "demo:track_on" } } ]
```

The other moments stay. `null` removes a moment.

For a launcher or a different object, write `"Rows": ["mcs:object_tools", "mcsp:repair_object"]` in place of `mcs:object_service`.
Then the repair of the object has sounds too.

#### The hands of an action

To show a tool in the hand during an action, write `Hand` in its row. The value is the id of a platform with `Use.Deploy.Type` `hand`:

```json
{ "From": "mcs:repair", "Hold": 6, "Hand": "mcsp:wrench_hand" }
```

- The hands come in from below when the player starts to hold the key. They go down when the player lets go or the action is done.
- `Hand` needs the key `Hold` of the row.
- A weapon in the hand goes away first and comes back after the action. The time of the action does not wait for it.
- Other players see the tool too.
- `mcsp:wrench_hand` is in all the repair presets of `mcsp`. `"Hand": null` removes it.

To move the tool, give its bone the motion `stroke` in `Model.Bones` of the hand platform. No animation file is necessary for this:

```json
{ "Bone": "wrench", "Motion": "stroke", "Axis": [0, 0, 1], "RotationGain": 42, "Frequency": 1.4,
  "Drive": [ { "Channel": "work" } ] }
```

| Key | Description |
|---|---|
| `Motion` | `stroke` turns the bone slowly one way and quickly back, again and again |
| `RotationGain` | Degrees from one end to the other |
| `Frequency` | Strokes in a second |
| `Drive` | `work` is 0 with no action and 1 during the action |

Put the pivot of the bone where the tool holds the nut. Then this end stays, and the hand moves with the other end.
For a different tool, copy `mcsp:wrench_hand` and change its model and its numbers.

#### An action of your own

A place, a row and an effect make an action of any type. No Java is necessary. Answer six questions:

| Question | Key |
|---|---|
| Where? | `Bone` and `Home` of the place |
| When? | `When` shows the row, `Ready` permits it |
| With which item? | `Item`, and `Needs` for the text that the player reads without it |
| How long? | `Hold` |
| What do the players hear and see? | `Cues`, `Outline` and `Hand` |
| What occurs? | `Does`: a list of effects and variables, in order |

This crate opens with a crowbar in 8 seconds, one time. `Variables` is in `Effects`, and `InteractZones` is in `Use`:

```json
"Variables": { "opened": { "ValueKind": "bool", "Initial": false, "Save": true, "Sync": true } },
"InteractZones": [
  { "Id": "lid", "Label": {"en": "Crate", "ru": "Ящик"}, "Outline": true,
    "Rows": [ {
      "Label": "Open the crate", "When": { "opened": false },
      "Item": { "Item": "demo:crowbar" }, "Needs": "demo.needs_crowbar",
      "Hold": 8, "Mark": "creak",
      "Does": [ { "Set": { "opened": true } }, { "Effect": "mark", "Name": "open" } ] } ] }
]
```

#### A jammer on a craft

A device with the block `Noise` is a jammer. Put its id in `Crew.Devices` of a craft or an object.
The variable `jammer` is its switch. It is off at first. Add the preset `mcs:jammer_switch` to a place.

```json devices
// data/demo/devices/roof_jammer.json
{ "Noise": { "Shape": "ball", "Major": 30 } }
```

| Key of `Noise` | Unit and default | Description |
|---|---|---|
| `Shape` | `"ring"` | `ring` is clean at the jammer. `ball` also covers the jammer |
| `Major` | blocks, 40 | The radius of the ring to the middle of its tube, or the radius of the ball |
| `Minor` | blocks, 20 | The radius of the tube of the ring. A ball does not use it |
| `VerticalScale` | times, 1 | The height of the field as a multiple of its width |
| `HeightOffset` | blocks, 0 | How far up the middle of the field is |
| `Channels` | none: all channels | The channels that it jams |

A ball stops the radio in the inner half of its radius. From there the radio gets better, and it is clean at `Major`.
The jammer moves with its craft. It does not need the engine, and it stops when the craft is destroyed.
It also jams the friends of the craft. A key of a craft can switch it: a row of `Use.Actions` with `{"Set": {"jammer": "next"}}`.
The bundled Abrams has this jammer: `data/breakline/devices/m1a2sep_jammer.json` in the jar of `breakline`.

#### Paints and layers

`Model.Variants` gives a maximum of 6 paints: an id, a texture and an icon. Add the row `mcs:camo` to a place.

The menu and the tooltip show a paint by the language key `mcs.camo.<Id>`. `Name` is only the name of the item with this paint.
MCS has these keys: `sand`, `green`, `green_black`, `black`, `blue`, `gray`, `khaki`, `dirty`, `dust`, `dusty`, `pink`, `pixel`, `red`,
`yellow` and `med`. For a different id, add the key `mcs.camo.<Id>` to `assets/<pack>/lang/en_us.json` and `ru_ru.json`.

`Model.Layers` puts more textures on the texture of the model. Use it for tape, dirt, a number or a mark.

```json
"Layers": [
  {"Id": "tape", "Texture": "textures/entity/molniya1_tape.png", "While": {"rounds_loaded": true}}
]
```

To make a layer from Blockbench:

1. Paint the part on its own layer of the texture.
2. Export this layer as a PNG that has the size of the texture. All other texels stay clear.
3. Export the texture without this layer. If you do not, the part always shows.
4. Add a row to `Layers`.

- The first row is the lowest layer. The last row is on top.
- `While` is a condition ([Conditions and variables](#conditions-and-variables)). If it is absent, the layer always shows.
- `{"rounds_loaded": true}` shows a layer while a round is on a point that a player loads at the point itself.
  `{"rounds_loaded": false}` shows it while there is none. These rounds do not count: a point with `Load`,
  a mount whose only point has a `Magazine`, and a mount with `Supply`.
- To put a layer on a round or a battery of the craft, write it in the `Model` of that part: [Change a present part](#change-a-present-part).
- A layer that has no clear texel replaces the full texture.
- The layers lie on each paint, and also on the texture of a destroyed craft.
- An item icon and the reference show the layers of a new craft.
- A layer cannot make a hole in the texture. For a part that goes away, use a bone.

Crafts, hand weapons, objects, batteries, rounds, mounts and headsets have the key `Layers`. Armour does not have it.

#### Decor

`Model.Decor` puts more models on a model. Use it for a bracket, a bag, a flag or an antenna that has no function.

```json
"Decor": [
  {
    "Id": "bracket",
    "File": "bedrock/mount_vog.json",
    "Texture": "textures/entity/dji_mavic_3pro.png",
    "Attach": {"Bone": "payload_mount", "Offset": [0, -2, 0], "Rotation": [0, 180, 0]},
    "While": {"rounds_loaded": true}
  }
]
```

- `Attach.Bone` is a bone of the model below. The decor moves with this bone, and `Offset` starts at its pivot. If `Attach` is absent, it lies on the origin of that model.
- `While` is a condition, as in `Layers`. A maximum of 8 rows is possible.
- A decor has no mass, no collision and no place to point at. A part that a player uses is not a decor.
- An item icon and the item viewer do not show it.

Crafts, batteries, rounds and mounts have the key `Decor`. For a hand weapon, use an option of `Crew.Hand.Parts` with its own `Model.File`.

#### What needs Java

A pack cannot add these things:

- A new type of craft, engine, bone movement or row effect.
- A new variable of the engine. A craft can have its own variables in `Effects.Variables`.

### Hand weapons

A hand weapon is a platform with `"Use": {"Deploy": {"Type": "hand"}}` and the block `Crew.Hand`.
Keys: [platforms.md](pack-format/platforms.md). A small full document: [hand-weapon.md](#hand-weapon).

#### Start from a parent

Write `From` with one of these parents. Do not write a hand weapon from zero.

| Parent | Use |
|---|---|
| `mcsp:rifle_hand` | Each usual rifle or machine gun |
| `mcsp:rifle_hand_catch` | The same, for a weapon whose bolt stays open after the last round |
| A bundled weapon, for example `mcsp:ak74` | A variant of this weapon |
| `mcsp:mg3` (a round) | A rifle round |

The parent gives the scale, the poses, the sway, the aim movement, the arms, the model for other players and `FireControl` for the mount `rifle`.
Your document gives these things:

| Block | Content |
|---|---|
| `General` | The name and the item |
| `Model` | The model, the texture and the file of the clips |
| `Body.Collision` | The collision model and the masses |
| `Weapons.Mounts` | The mount `rifle`: the round, the magazine, the rate of fire, the sounds of the shot |
| `Crew.Hand.Parts` | The slots for the parts, and the selector |
| `Crew.Hand.Cues` | The clips and the sounds. Start the list with `"..."` to keep the rows of the parent |

#### Bones

All names: [NAMES.md](#names-in-a-pack), section "Bones of a hand weapon". These bones have a function in the parent or in the mount:

| Bone | Function |
|---|---|
| `fire` | The muzzle. The round starts here |
| `leftarm`, `rightarm` | The hands of the player |
| `sight_iron_aim` | The point on the line of view while the player aims, if the weapon has iron sights |
| `eject` | The point where the case goes out |
| `_cb_<slot>` | The place of a slot |
| `barrel` | The part that glows when it is hot |
| `collision` | The parent of the boxes in the collision model. The player picks the weapon up at this bone |

If the parts of the model are below one top bone, a clip can move the full weapon. The bundled models have the top bone `main`.

#### Position in the hands

`Crew.Hand.Motion` has all poses. A pose is an offset in pixels and a rotation in degrees.

| Entry | Pose |
|---|---|
| `hip` | The weapon in first person |
| `third` | The weapon in the hand of the player that others see |
| `sprint`, `wall`, `menu`, `rest` | During a sprint, near a wall, in the parts menu, on a bipod |
| `hold` | The kick of a shot, the sway, the breath and the steps |
| `clip` | The bone of a clip that turns the camera |

First set `hip`. Then set `third`. Change the other poses only if they look wrong.

- For a light rifle, use `"hold": {"From": "mcsp:light_rifle_hold"}`.
- For a bipod, use `"rest": {"From": "mcsp:bipod", "Feet": ["bipod_left", "bipod_right"]}`.
- An option of a slot can replace an entry with its own `Motion`.

#### Shots

- `Launch.Energy` in joules and `Body.Mass` of the round give the speed of the round.
- `Launch.Recoil` is the kick, in newton seconds.
- `RateOfFire` is in rounds per minute.
- `"When": {"sprint": {"Max": 0.25}}` stops the fire during a sprint.
- `"Release": "operator"` starts the round at the muzzle that the player sees.
- `Heat` makes the barrel hot. A hot barrel fires more slowly and with a larger spread. At 1, the weapon stops until the heat is `Resume`.
- `Trigger` gives the number of rounds for one press. If no row applies, the fire is automatic.

A cue with `"On": "fire"` plays at each shot. `mcsp` has cues for the flash (`rifle_flash`), for the case (`case_556`)
and for the camera (`rifle_shot` is a shake).

#### Magazine and round

`Points[].Magazine` has the capacity and the times of the reload. `EmptyDuration` is the time with an empty magazine.
With `"Infinite": true`, the player needs no rounds in the inventory. All bundled hand weapons use this value.

A round is a document in `projectiles`. Start it from `mcsp:mg3`:

```json projectiles
// data/demo/projectiles/556_ball.json
{
  "From": "mcsp:mg3",
  "General": { "Name": "5.56mm Rounds", "Stack": 64, "Order": 11, "RoundsPerItem": 30 },
  "Body": { "Mass": 0.004 },
  "Rules": { "PenetrationDepth": 5, "Penetration": { "Power": 22 } },
  "Motion": { "Launch": { "MuzzleVelocity": 400, "MuzzleVelocitySpread": 0.002, "Dispersion": 0.02 } }
}
```

- `Rules.PenetrationDepth` is for worn armour. `Rules.Penetration` is for blocks and bodies. `Rules.ArmorClass` is for vehicles.
- `Rules.Warhead.ContactDamage` is the damage to the hull of a vehicle for a direct hit. Write it for each warhead that explodes.
- `Rules.Warhead.Blast.ArmorClass` lets the blast damage each hull of that class or lower. The damage is `ContactDamage` at the hull and 0 at `KillZone`.
  `Thermobaric.ArmorClass` does the same. Without this key, the blast only pushes a vehicle: [The blast wave](#the-blast-wave).
- `Rules.Kinetic.DamageRate` is the damage for each kilojoule of the hit.
- `Motion.Launch.Pellets` makes a round of a shotgun.

#### The blast wave

Each explosion with `ChargeMass` makes a blast wave. It is an invisible sphere that grows and throws bodies, items and vehicles.
The wave does no damage. `ChargeMass` is the mass of the explosive in kilograms, so take it from the real round.

The game looks at the blocks around the explosion before it breaks them:

- In the air, the push goes in all directions.
- On the ground, the push goes up and to the sides. The ground also throws soil up, so a vehicle above the explosion gets the strongest push.
- In a hole, almost all of the push goes straight up. A buried mine is this case.
- Below the top face of a block, the charge throws more soil, so a vehicle above it gets a stronger push.
  The ground around it stops the level fragments. They go up in a cone.
- A deep charge pushes, but it does no blast damage. For 7.5 kg the limit is 0.5 blocks of ground (estimate).
  The limit grows with the cube root of `ChargeMass`. The ground does not stop a shaped charge jet or fire.
- A wall, or a vehicle, stops the wave for each thing behind it.

A push below one wheel lifts that corner, so the vehicle can turn over. A heavy vehicle moves less.
A strong push can break wheels and doors off: [Parts that come off](#parts-that-come-off).

No key is necessary for this. The block `Wave` changes it:

```json
"Rules": {
  "Warhead": {
    "Blast": { "Power": 8, "BlastRadius": 12, "KillZone": 3, "BlastDamage": 60, "ChargeMass": 7.5 },
    "Wave": { "PushScale": 1.5, "Focus": { "Direction": "up", "HalfAngle": 45, "Share": 0.5 } }
  }
}
```

- `PushScale` multiplies each push. With 0, the wave pushes nothing.
- `Reach` is the distance at which the wave ends, in blocks. Without it, `ChargeMass` gives the distance.
- `Speed` is how fast the sphere grows, in blocks per second.
- `MaxThrowSpeed` is the greatest speed that the wave gives a thing. A living thing gets 60 % of it at most.
  It limits the flight only. With RagdollQuista, the arms and legs of a body tear by the full wave.
  Without this limit, a person or a light car on a mine flies much too far.
- `Focus` is for a charge that has a direction by itself. `Share` of the charge goes in a cone with the angle `HalfAngle`.
  `"up"` points away from the earth, for example for a mine. `"flight"` points along the flight of the round.

The wave can also break a door or a wheel off a vehicle: [Parts that come off](#parts-that-come-off).

The wave does not break item frames, paintings or leash knots off their block. Units and defaults: [projectiles.md](pack-format/projectiles.md).

#### A launcher

A launcher is a hand weapon with a rocket as its round. Make the weapon with [hand-weapon.md](#hand-weapon).
The round can have these keys. You can use each of them alone:

- `Motion.Propulsion.Units[].Ignition` with `{"Delay": 0.1}` starts the engine 0.1 seconds after the launch. A round cannot use `When` here.
- `"On": "ignite"` is the event at the start of the engine. It occurs one time for each round. Its `When` can read only `random`.
- `Model.Clips` is the animation file of the round. The event `flight` plays a clip from the launch, and `ignite` from the start of the engine.
  Example: fins that open. The clip plays one time. Then the bones stay as they are in its last frame.
- The cue of such a clip cannot have `When`. The clip cannot have `Fit`, `Shows`, `Busy` or `Sounds`. With one of them, the pack does not load.
- A clip of a `launch` cue moves the weapon that fires the round, not the round.
- `Motion.Drop.RollRate` is the turn around the nose, in degrees per second. If `AxialRoll` is false, the round does not turn.

Units and defaults: [projectiles.md](pack-format/projectiles.md).

```json projectiles
// data/demo/projectiles/80mm_rocket_grenade.json
{
  "From": "fpvdrones:70mm_rocket",
  "General": { "Name": "Rocket Grenade", "Stack": 4, "Order": 12 },
  "Model": {
    "File": "demo:bedrock/80mm_rocket_grenade.json",
    "Texture": "demo:textures/entity/80mm_rocket_grenade.png",
    "Clips": "demo:animations/80mm_rocket_grenade.animation.json"
  },
  "Body": { "Mass": 2 },
  "Motion": {
    "Drop": { "Mass": 2, "RollRate": 720 },
    "Propulsion": {
      "Units": [
        {
          "Engine": { "Type": "rocket", "Timing": { "Phases": [{ "Duration": 0.5, "Thrust": 400 }] } },
          "Drives": [{ "Type": "nozzle", "Axis": [0, 0, -1] }],
          "Ignition": { "Delay": 0.1 }
        }
      ]
    }
  },
  "Effects": {
    "Cues": [
      { "On": "ignite", "Clip": "#fins_open" },
      { "On": "detonate", "From": "fpvdrones:air_blast_rocket" }
    ]
  }
}
```

The list `Cues` replaces the list of the parent. Write all the cues that the round needs.

In the mount of the weapon, `ShowLoaded` draws the loaded round at the `Attach` of its point:

```json platforms
"Weapons": {
  "Mounts": [
    {
      "Id": "rifle",
      "Projectile": "80mm_rocket_grenade",
      "ShowLoaded": true,
      "Points": [
        {
          "Id": "rifle",
          "Attach": { "Bone": "fire" },
          "FirePosition": "fire",
          "Magazine": { "Capacity": 1, "Reload": { "Duration": 3 } }
        }
      ]
    }
  ]
}
```

- After the shot, the weapon does not show the round. During the reload, it shows the round when the magazine shows its rounds.
- Without this key, a hand weapon draws no round, and a craft draws its rounds. With `false`, a craft does not draw them.
- If a part of the weapon hides the bone of `Attach`, the weapon does not show the round.

#### Parts and the selector

A slot is a row of `Crew.Hand.Parts`. It operates as a slot of armour, with these additional keys:

- `Key` changes to the next option without the menu. The key U opens the menu.
- `General.Item` of an option is the item that the player needs. Without it, the option is always available.
- `Use.Aim` of an option changes the aim: see "Sights and optics".
- `Use.FirePosition` moves the muzzle, for example to the end of a suppressor.
- `Use.Handling` changes the kick, the sway, the spread and the speed of the round.
- `Use.FireControl` selects a different mount, for example a grenade launcher.
- `Sets` changes a second slot at the same time.
- `Model.HideBones` hides bones of the weapon, for example the iron sights below a scope.
- `Rail` lets the player move the part along a rail.
- The model of a part must be in the same pack as the model of the weapon.

A suppressor has the word `suppressed` in `General.Tags`. The variable `part.muzzle.suppressed` then selects the sound of the shot.
`Use.Handling.Stealth` decreases the distance at which NPCs and animals hear the shot.

The selector is a slot without a model. `Trigger` reads its option.

#### Clips

Write the file in `Model.Clips`. Then a cue names a clip as `#<name>`. The name is the full key in the file.
A file with the key `animation.model.fire` needs `#animation.model.fire`.

| Event or condition | Clip |
|---|---|
| `"On": "draw"`, `"On": "holster"`, `"On": "inspect"` | Take the weapon, put it away, look at it |
| `"On": "fire"` in the cues of the mount | Shot |
| `"While": {"aim": {"Min": 0}}` | The usual pose. This condition is always true |
| `"When": {"mount.rifle.reload": {"Min": 0.001}, "mount.rifle.empty": false}` | Reload with rounds in the magazine |
| `"When": {"mount.rifle.reload": {"Min": 0.001}, "mount.rifle.empty": true}` | Reload with an empty magazine |
| `"On": "fit", "When": {"part": "selector", "option": "semi"}` | The selector moves |

- If two clips move one bone, the clip with the higher `Layer` moves it. The bundled weapons use 0 for the usual pose and the shot,
  2 for an action and 3 for `holster`.
- `"Fit": "rifle"` changes the speed of the clip to the time of the reload.
- `Stops` gives the clips that this clip ends.
- `"Sounds": true` plays the sounds that are in the clip.
- `Marks` gives a name to a time in the clip. The event `mark` then plays a cue at this time.

#### Example: a rifle

This rifle has a slot for a scope, a slot for a suppressor, and a selector. The scope is an example in "Sights and optics".
The model has the bones `main`, `fire`, `eject`, `barrel`, `leftarm`, `rightarm`, `_cb_optic`, `_cb_muzzle`,
`sight_iron_aim`, `sight_iron_rear` and `sight_iron_front`.

```json platforms
// data/demo/platforms/rifle.json
{
  "From": "mcsp:rifle_hand",
  "General": { "Name": "Demo Rifle", "Stack": 1, "Order": 10, "Icon": {} },
  "Model": {
    "File": "bedrock/rifle.json",
    "Texture": "textures/rifle.png",
    "Clips": "demo:animations/rifle.animation.json"
  },
  "Body": {
    "Collision": {
      "Model": "bedrock/collision/rifle.json",
      "Groups": [{ "Id": "rest", "Bones": [], "Mass": 3.5 }]
    }
  },
  "Crew": {
    "Hand": {
      "Motion": { "hip": { "Offset": [0.84, -4.45, -5.25] }, "hold": { "From": "mcsp:light_rifle_hold" } },
      "Parts": [
        {
          "Id": "optic",
          "Label": "Optic",
          "At": "_cb_optic",
          "Default": "none",
          "Options": [{ "Id": "none" }, { "Id": "vs14", "From": "optic_vs14" }]
        },
        {
          "Id": "muzzle",
          "Label": "Muzzle",
          "At": "_cb_muzzle",
          "Default": "none",
          "Options": [
            { "Id": "none" },
            {
              "Id": "suppressor",
              "General": { "Label": "Suppressor", "Mass": 0.4, "Tags": ["suppressed"] },
              "Model": { "Bone": "muzzle_suppressor", "File": "bedrock/parts/rifle/suppressor.json" },
              "Use": { "FirePosition": "muzzle_suppressor_fire", "Handling": { "KickScale": 0.92, "Stealth": 0.7 } }
            }
          ]
        },
        {
          "Id": "selector",
          "Label": "Selector",
          "Default": "auto",
          "Key": { "Name": "key.keyboard.b", "When": { "mount.rifle.reload": { "Max": 0 } } },
          "Options": [
            { "Id": "auto", "General": { "Label": "Auto" } },
            { "Id": "semi", "General": { "Label": "Semi" } }
          ]
        }
      ],
      "Cues": [
        "...",
        { "While": { "aim": { "Min": 0 } }, "Clip": "#idle" },
        { "On": "draw", "Clip": "#draw" },
        { "On": "holster", "Clip": { "Id": "#hide", "Layer": 3 } },
        {
          "When": { "mount.rifle.reload": { "Min": 0.001 } },
          "Clip": { "Id": "#reload", "Layer": 2, "Fit": "rifle", "Sounds": true }
        }
      ]
    }
  },
  "Weapons": {
    "Mounts": [
      {
        "Id": "rifle",
        "Projectile": "556_ball",
        "Points": [
          {
            "Id": "rifle",
            "Attach": { "Bone": "fire" },
            "FirePosition": "fire",
            "Magazine": { "Capacity": 30, "Reload": { "Duration": 1.95, "EmptyDuration": 2.17, "Infinite": true } }
          }
        ],
        "Release": "operator",
        "When": { "sprint": { "Max": 0.25 } },
        "Launch": { "Energy": 320, "Recoil": 6 },
        "RateOfFire": 650,
        "Trigger": [{ "When": { "part.selector": "semi" }, "Rounds": 1 }],
        "Cues": [
          { "On": "fire", "From": "mcsp:m4a1_fire", "Shake": ["mcsp:rifle_shot", "mcs:muzzle_blast"], "Clip": "#fire" },
          { "On": "fire", "When": { "part.muzzle.suppressed": false }, "From": "mcsp:rifle_flash" },
          { "On": "fire", "From": "mcsp:case_556" }
        ]
      }
    ]
  }
}
```

#### Errors at the load

- `Crew.Hand` needs `"Type": "hand"` in `Use.Deploy`, and the opposite.
- Each `Mount` in `Weapons.FireControl` must be a mount of the weapon.
- Two slots or two options cannot have the same id. An id has only a-z, 0-9 and `_`.
- `Default` must be the id of an option. A key can be on one slot only.
- A clip with `#` needs `Model.Clips`.

#### What needs Java

- A new way to fire that `Trigger`, `RateOfFire` and `Burst` cannot give.
- A new value of `Release`.

### Mines and charges

A mine is an object with the function `charge`. The function names a round. When the charge goes off, that round explodes.
The walkthrough [crafts/mine.md](#mine-or-charge) has a full document for each kind.
The pack FPV Drones has two mines: `tm62` (anti-tank) and `petal_mine` (anti-personnel).
Keys: [objects.md](pack-format/objects.md) and [projectiles.md](pack-format/projectiles.md).

#### An object on the ground

| Key | Description |
|---|---|
| `World.Object` of a round | The item of the round puts this object down. The player right-clicks the top face of a block |
| `Body.Hull.Health` | At 0 the charge goes off. Absent: 100 |

- An object on the ground has a physics body. It falls, a push moves it, and a craft touches it.
- A [buried object](#buried-objects) has no physics body.
- An object with no `General.Stack` has no item of its own. It uses the item of the round of its charge.
- The item of a round has no state. The damage and the detonator of the object are lost in it.

#### The function `charge`

Write it in `Use.Functions`. An object can have one. Only `Type` and `Round` are necessary.

```json objects
"Use": {
  "Functions": [
    {"Type": "charge", "Round": "fpvdrones:tm62", "Fuze": {"Bone": "fuze"}, "ArmingDelay": 5,
     "When": {"load": {"Min": 150}}, "TriggerDelay": 0.25}
  ]
},
"Effects": {
  "Cues": [
    {"On": "mark", "When": {"name": "trigger"}, "Sound": {"Loudness": 75, "Sample": "fpvdrones:tm62/trigger_0"}}
  ]
}
```

| Key | Unit and default | Description |
|---|---|---|
| `Round` | required | The round that explodes |
| `Fuze.Bone` | none | The bone of a detonator that the player sets and removes. Without `Fuze`, the charge always has it |
| `ArmingDelay` | seconds, 3 | The time to the armed charge. It starts at the set detonator, or at the placement without `Fuze` |
| `When` | none | The armed charge explodes when this is true. Without it, only a radio signal, a blow or an explosion does |
| `TriggerDelay` | seconds, 0 to 60, 0 | The time from the trigger to the explosion. The trigger is `When`, a radio signal or `SelfDestruct` |
| `Sense.Reach` | blocks, 0.5 to 32 | The charge feels targets to this distance. Without `Sense`, it feels only what touches it |
| `Sense.Targets` | both | `craft`, `living` |
| `SelfDestruct.After` | seconds | The time from the armed charge to its end. Time in a chunk that is not loaded counts |
| `SelfDestruct.Share` | 0 to 1, 0.5 | The chance that the charge explodes then. If not, it goes away |
| `Cord.Reach` | blocks, 1 to 64 | The longest cord to a second charge. Without `Cord`, a player cannot tie one |

With a `TriggerDelay`, the charge sends the mark `trigger` at the trigger, and it explodes after the delay.
A fast vehicle moves during this time: at 38 km/h it goes 2.6 blocks in 0.25 s.

- What touches the mine at the explosion gets the contact damage. A radio charge and a timer also give it.
- A player cannot pick up a charge that is set off. If he removes the detonator during the delay, the charge does not explode.
- A destroyed mine does not wait. A mine that a different explosion sets off does not wait.

The player gets the menu from the preset `mcs:charge_service`: "Set detonator", "Bury", "Clean off the soil",
"Remove detonator" and "Pick up". Write it in a place of the object.
The last two show only when no soil covers the object. The rows send the marks `fuze`, `dig` and `brush`.

#### What sets off a charge

The condition `When` can read these [variables](#conditions-and-variables). The game asks it only while the charge is armed.

| Variable | Value |
|---|---|
| `load` | The mass on the charge in kilograms |
| `near` | The distance to a target in blocks. It is 0 for a target on the charge, and very large with no target |
| `target_mass`, `target_speed` | The mass (kg) and the speed (blocks per second) of this target |
| `hostile` | true, if the charge and the target have a side and the sides differ |
| `passed` | The number of targets that came into `Sense.Reach` and went away alive |
| `armed_time` | The seconds since the charge was armed |
| `lifted` | true while a player picks up the armed object |
| `signal`, `signal_lost` | true or false: [Radio charge](#radio-charge) |
| `fuze` | `none`, `out`, `in` |
| `armed`, `corded` | true or false |

- A charge feels a load on its upper face. This is the face that looks most upward as the charge lies now.
  So a charge on its side or on its back also feels a load.
- A target is a living thing, a vehicle, or a boat or cart with a person. A spectator and a drone pilot are not targets.
- A flying player in creative mode and a player who rides are not targets. A placed object is not a target.
- A side is a Minecraft team or the side of a squad. The side of a charge is the side of the player who put it down.
- With `Sense`, the game asks the condition for each target, the nearest first.
- For a vehicle, `load` is its mass divided by the number of its wheels and tracks: [A mine roller](#a-mine-roller).
- A lift with "Pick up" or a wrench sets `lifted`. A condition with `lifted` is a trap.

#### Buried objects

`Body.Bury` lets a player bury the object. `"Bury": {}` is sufficient.
An object with `Weapons.Mounts`, `Weapons.FireControl` or a bone with `"Body": true` cannot have it.

| Key | Unit and default | Description |
|---|---|---|
| `Depth` | blocks, 0.125 | How far the object goes down |
| `Cover` | 0.05 to 1, 0.35 | The part of its top that has the look of the block |
| `Bones` | none | The bones that stay above the ground. Only these show when the object is buried |
| `Blocks` | `["#minecraft:mineable/shovel"]` | The blocks and block tags in which a player can bury it |
| `Soil.Radius`, `Soil.Life` | blocks and seconds, none | A spot of fresh soil around it. Rain removes it 4 times as fast |

- A buried object has no physics body. A body goes through it, and a push does not move it.
- If its block goes away, the object comes out of the ground and falls.
- "Clean off the soil" needs a brush. After it, the object stays low, and a player can bury it again.
- A row condition can read `buried`, `buriable` and `cover` (0 to 1).

A charge in the ground throws the soil up. A vehicle above it gets a stronger push: [The blast wave](#the-blast-wave).

#### A mine on a mine

The effect `stack` of a row in `Use.Rules` puts a second object on this one. It has no arguments.
The TM-62 has this row:

```json objects
"Use": {
  "Rules": [
    {"Item": {"Item": "fpvdrones:tm62"}, "Does": [{"Effect": "stack"}]},
    "mcs:use_object"
  ]
}
```

A player holds the item and right-clicks the object. The new object goes on the top.
If the object already has one on it, the new one goes on the highest one.

- `Item` names the item that the row takes. It can be the item of an object, or of a round with `World.Object`.
- Keep `mcs:use_object` in the list. Without it, the object has only your rows.

In the ground:

- "Bury" on one object of a stack buries the whole stack. The brush uncovers the whole stack.
- A buried object lies `Depth` under the face of the block, or directly under the buried object above it.
- When the upper object is gone, the lower one comes up after at most 1 s.
- The solid of a TM-62 is 2 pixels high. A buried one has its lid at the face of the block. A full block takes 8 of them.
- Each object of the stack needs the block in `Bury.Blocks`. An object without `Body.Bury` can stay only on the top.
- A player can also use the item on a buried mine. The new one stands on the face of the block.
  A buried object that is higher than its `Depth` goes down under the new one.
- If the block cannot take the stack, the player reads "It does not go into this block".

Two charges on each other make one explosion with the sum of their charges: [Charges that explode together](#charges-that-explode-together).

#### Cords

Add `Cord` to the charge and the preset `mcs:charge_cord` to its place. Without `Cord`, the row "Tie with cord" does not show.

1. Hold a string and use "Tie with cord" on the first charge.
2. Within 30 seconds, use it on the second charge. One cord uses one string.

The two charges explode together. The shorter `Cord.Reach` of the two counts. Shears cut the cord.

#### Charges that explode together

- An explosion near a placed charge sets it off. A round that hangs on a craft or lies as an item needs `Rules.Fuze.Chain`.
  The TM-62 and the petal mine have it: `"Fuze": {"Chain": {}}`.
- `Rules.Fuze.Chain.Reach` of the round is the distance to an explosion of 1 kg. It is 1 block, if the key is absent.
- The distance grows with the cube root of `ChargeMass` of the explosion: 2 times as far for 8 kg. A block does not stop it.
- An explosion and the charges that it sets off make one explosion, if they are near each other. Its charge is their sum.
  "Near" is a distance in blocks: the cube root of the sum in kilograms.
- So two mines [on each other](#a-mine-on-a-mine) make a larger explosion than one mine.
- A round with a [`Cluster`](#a-round-that-throws-out-things) does not join a larger explosion. Each round of a dropped stack throws out its own children.

#### Radio charge

A charge hears a remote if these two things are true. Its `When` reads `signal` or `signal_lost`, or it has no `When`.
Its `Crew.Devices` has a device with `Receive`, for example `fpvdrones:receiver`.
`Transmitters` of the device names what can control it.

```json objects
"Crew": {"Devices": [{"Device": "fpvdrones:receiver"}]}
```

- Right-click the charge with the remote to pair them. The player who does this owns the charge. Sneak and right-click
  the charge to free it.
- A right-click with the remote sends one signal to each paired object. A remote can have 8 objects.
- A click on a block that does something, such as a door or a chest, sends no signal.
- A click on a craft within 5 blocks sends no signal.
- The signal goes 350 blocks. The server setting `signalRangeMultiplier` changes this.
- Blocks between the player and the charge, or [a jammer](#a-jammer-on-a-craft), can stop the signal.
- A charge that is not armed hears no signal.
- `signal_lost` is true while the owner is in the world and the radio does not get to the charge.
  Such a charge explodes when the owner goes too far, or when a jammer comes.

#### A mine roller

A roller needs no key. Add a collision group with a large `Mass` low in front of the wheels. It has one bone.

```json platforms
"Body": {
  "Collision": {
    "Groups": [{"Id": "roller", "Bones": ["roller"], "Mass": 3000, "Health": 200, "Damage": 0}]
  }
}
```

- When the roller touches a charge, `load` is the `Mass` of the group, if it is larger than the load of a wheel.
- `ContactDamage` of the round goes to the part that touches the charge. With `"Damage": 0`, the part passes none to the hull.

#### Mine detector

A device with the block `Detector` gives the variable `detector`. Put its id in `Crew.Devices` of a craft or an object.

```json devices
// data/demo/devices/mine_detector.json
{ "Detector": { "Reach": 2.5, "HalfAngle": 45 } }
```

| Key of `Detector` | Unit and default | Description |
|---|---|---|
| `Reach` | blocks, 2.5 | The largest distance at which it feels metal |
| `HalfAngle` | degrees, 45 | The half angle of the cone in front of the carrier |

- It feels a placed object with `Link.Metal` above 0. It also feels it through blocks.
- `Link.Metal` is 0 to 1. Absent: 0. The TM-62 has 1, and the petal mine has 0.1 (estimate).
- `detector` is 0 to 1. More metal and a smaller distance give a larger value.
- The engine gives no item, sound or picture for it. Add cues that read `detector`.

#### A round that throws out things

`Rules.Warhead.Cluster` makes a round that leaves mines or small bombs when it explodes.

```json projectiles
"Rules": {
  "Warhead": {
    "Cluster": {"Object": "fpvdrones:petal_mine", "Count": 24, "Speed": 12, "Direction": "up", "HalfAngle": 70}
  }
}
```

| Key of `Cluster` | Unit and default | Description |
|---|---|---|
| `Round` or `Object` | one is required | What each child is: a round that explodes, or an object that stays. An id or a block with `From` |
| `Count` | 1 to 256, 1 | The number of children |
| `Speed` | blocks per second, 10 | The speed that the charge gives to a child |
| `Direction` | none: all directions | `up` points away from the ground. `flight` points along the flight of the round |
| `HalfAngle` | degrees, 45 | The cone around `Direction`. Without `Direction`, it is a load error |
| `SpeedShare` | 0 to 1, 1 | The share of the speed of the round that a child keeps |
| `Fuse` | seconds, at the landing | Only for `Round`: the time to its explosion, also in the air |
| `Line.Length` | blocks | The children do not fly. They lie in a line, back along the way of the round |

- An object child lies with its detonator in. The player who fired the round owns it.
- The rounds of a `Line` explode together after `Fuse`, at most 64 each tick.
- `Line` with `Object` puts the objects in a line, for example a row of mines.
- A round cannot be its own child.
- Of the children that fly, at most 4 explode each tick. The game places at most 16 objects each tick. The others wait.
- A child flies for 20 seconds at most. Then a round with no `Fuse` explodes in the air, and an object does not appear.
- A child that flies is lost if the chunk where it lands is not loaded.

A round with only a `Cluster` does no damage itself.

### Tips on the screen

A tip is a card that shows one time for each player, for example when the player holds your weapon for the first time.
The screen gets dark, and a click closes the tip. Write it in a file in the folder `assets/<pack>/mcs/cards`.

1. Give the tip an `Id` and the `Kind` `tip`.
2. Write in `When` the condition that opens it.
3. Write the text in `Card.Body`. `Card.Title` is a short text for a player with a lower card detail.
4. Write in `Light` the thing that stays bright. Without `Light`, the card is at the centre of the screen.
5. If the tip tells the player to do something, write in `Done` the condition that is true when the player does it.

```json cards
"Cards": [
  {
    "Id": "demo:tip.map",
    "Kind": "tip",
    "When": {"held.kind": "remote", "screen": "none"},
    "Done": {"screen": "map"},
    "Card": {"Title": "tip.demo.map.short", "Body": "tip.demo.map"}
  }
]
```

- When `Done` is true, the tip ends and does not show again. Without `Done`, the player must click.
- If the condition in `When` stops before the click, the tip ends, but it shows again the next time.
- `Done` is only for a tip. On a different kind of card, it is an error.

A tip for a weapon does not need a list of weapons. Ask for the slot:

```json cards
"Cards": [
  {
    "Id": "demo:tip.light",
    "Kind": "tip",
    "When": {"held.part.light": "off", "screen": "none"},
    "Done": {"held.part.light": "on"},
    "Card": {"Body": "tip.demo.light"}
  }
]
```

| Name | Value |
|---|---|
| `held.kind`, `held.id` | The kind and the id of the item in the hand |
| `held.part.<slot>` | The option in this slot of the weapon in the hand. Empty if the weapon does not have the slot |
| `aiming` | `true` while the player aims |
| `held.zoom` | `wheel`, `key` or `none`: what changes the zoom of the sight |
| `held.zoom_used` | `true` after the player changed the zoom of this weapon |
| `voice.server`, `players.listed` | A voice server is on. The number of the other players on the server |
| `screen` | The open screen: `none`, `inventory`, `map`, `viewer`, `setup`, `players` and more |

`"Light": {"Widget": "held.sight"}` lights the glass of the sight while the player aims.
`"Light": {"Widget": "tooltip"}` lights the tooltip of the item under the mouse.

Keys: [cards.md](pack-format/cards.md).

### Visibility

`Model.Visibility` hides a small thing until a player looks at its place from near. Use it for a buried mine, a launcher or a small robot.
It is on objects and on crafts. The server always has the thing. Only the picture of the player changes.

```json objects
"Model": {
  "Visibility": {"Distance": 8, "Angle": 20, "Time": 0.6, "Memory": 8}
}
```

| Key | Unit and default | Description |
|---|---|---|
| `Distance` | blocks, required | How near a player must be to see a thing that has the colour of its ground, by day, with no zoom |
| `Angle` | degrees, 20 | How near the middle of the view the thing must be. A zoom makes the angle smaller |
| `Time` | seconds, 0.6 | How long the player must look |
| `Memory` | seconds, 8 | How long he still sees it after he looks away |
| `When` | none: always | The rule applies only while this is true |

A thing that the player does not see is not drawn, has no card and cannot be picked.
A thing that the player starts to see fades in. All its parts fade in together.
A player can put a block where an object with `Visibility` is. A block that does not go in would show the object.
A spectator and the pilot of the craft always see it. The distance changes:

| Cause | Factor |
|---|---|
| The colour of the thing differs from the ground | 1 to 2.5 times. A TM-62: 1 on grass, 2.5 on light grey concrete |
| Dark | down to 0.25. Night vision, its potion and a thermal picture remove this |
| Zoom, also of a spyglass | times the zoom |
| The player sneaks | 1.5 |
| Buried | 0.5 |
| A plant in the block of a thing that is not higher than one block | 0.5 |

A craft can hide only while it stands:

```json platforms
"Model": {
  "Visibility": {
    "Distance": 24,
    "When": {"controlled": false, "speed": {"Max": 0.5}, "vertical_speed": {"Min": -0.5, "Max": 0.5}}
  }
}
```

A mine that hides only in the ground. While it lies on the ground, each player sees it:

```json objects
"Model": {
  "Visibility": {"Distance": 8, "When": {"buried": true}}
}
```

A squad of bots notices a mine by the same law as a player, and walks round it. A squad drives no craft.

### Sights and optics

A sight is an option of a slot with the block `Use.Aim`. The same block in `Crew.Hand.Aim` is the aim of the weapon without a sight.
Keys: [presets/parts.md](pack-format/presets/parts.md) and [presets/lenses.md](pack-format/presets/lenses.md).

| Thing | How to make it |
|---|---|
| Iron sights | `Aim` with `Bone`, without `Lens` |
| Red dot or holographic sight | `Lens` with `"Picture": false` and a `Dot` |
| Scope with magnification | `Lens` and one or more values in `Zoom` |
| Thermal sight | `Lens` and `"Sensors": {"Availability": "only", "Ids": ["mcs:thermal"]}` |
| Side sight | `"Canted": true`. The key that swaps the hands (F) tilts the weapon |
| Screen on a weapon | The block `Screen` of the option |
| Night vision on the head | The block `Eyepiece` of an armour module |
| Sight of a craft | `Crew.Camera`, or `Camera` of a seat, and a document in `interfaces` |

`mcsp` has these sights in `presets/parts`: `rifle_scope` (1-6x), `rifle_scope16`, `optic_romeo8t` (red dot),
`optic_ngsw` (1-8x with a rangefinder) and `rifle_reap_ir` (thermal). If one of them is similar, start from it. The
model of the sight must be in the pack of the weapon. So make your own model with the same bones, and write its file:

```json platforms
"Crew": {
  "Hand": {
    "Parts": [
      {
        "Id": "optic",
        "Label": "Optic",
        "At": "_cb_optic",
        "Options": [
          {
            "Id": "scope",
            "From": "mcsp:rifle_scope",
            "Model": { "File": "bedrock/parts/optics/scope.json", "Texture": "textures/scope.png" }
          }
        ]
      }
    ]
  }
}
```

#### The aim

- `Bone` is a bone without cubes on the line of the sight. When the player aims, the game puts it on the line of view.
- `Distance` is the distance from the eye to this bone, in blocks.
- `Zoom` is the magnification. A list gives the stops for the mouse wheel. `ZoomKey` changes the stop with a key.
- `Duration` is the time to raise the weapon. `OutDuration` is the time to lower it.
- `Blur` makes the screen around the sight less sharp.
- `Ranges` gives the ranges that the player can set.
- An option that covers the iron sights hides their bones with `Model.HideBones`.

#### The model of a sight

Make the sight in the space of the weapon, at its usual place on the rail. The front is -Z, and the eye has a larger Z.
A sight with glass has these bones:

```
optic_demo                  the body. Its pivot is the pivot of the bone "_cb_optic"
  optic_demo_aim            no cubes: on the axis of the lens, at the glass near the eye or a small distance behind it
  optic_demo_ocular         one flat cube on the glass near the eye
  optic_demo_objective      one flat cube on the front glass
```

- The centres of the two glasses and the pivot of the aim bone are on one line.
- The game draws the picture on the ocular bone. The size of this cube is the size of the picture.
- `"Shape": "ROUND"` makes a circle in the cube. `"Shape": "GLASS"` uses the outline of the cube.
- If a sight has two pieces of glass, write the front glass first in `Oculars`.
- A lens of a hand weapon needs `Ocular` or `Oculars`, and `Objective`. If one is absent, the load gives an error.

#### The lens

For a scope, `ObjectiveSize`, `FieldStop`, `Distortion`, `Aberration` and `Vignette` set the look of the glass.
`"Plane": "FFP"` makes the reticle larger with the zoom.

A scope shows a second picture of the world. This costs frames per second.
With a shader pack or with the graphics setting "Fabulous!", the scope can show an enlarged part of the main picture as a replacement.

For a red dot, write these values:

| Key | Value | Effect |
|---|---|---|
| `Picture` | `false` | The player sees the real world through the glass |
| `Window` | `true` | No dark tube around the glass |
| `ExitPupil` | `false` | No dark ring when the eye moves |
| `ReticleBlend` | `"LIGHT"` | The reticle is light |
| `Distortion`, `Aberration`, `Vignette`, `Glint` | `0` | The glass is flat |

#### The reticle

`Lens.Reticle` is a square texture. The edge of the texture is the edge of the picture.
`Lens.Dot` draws a reticle without a texture: a dot, a ring and marks.

- The angles of `Dot` and `Ring` are in degrees. 1 MOA is 0.0167 degrees.
- `Levels` makes the reticle brighter in front of a bright world.
- `Dot.Marks` draws lines, circles, shapes and numbers. `Unit` is `MOA` or `MIL`.
- `Marks.Fit` makes the reticle as large as the glass at one zoom. Then `Dot.Angle` must be 0, and `Ring` is not permitted.
- `Repeat` copies a mark. `Mirror` copies it to the opposite side.
- `Marks.Rangefinder` shows the range: hold the sight on a target. Example: `mcsp:optic_ngsw`.

A shape needs these keys:

| `Shape` | Keys |
|---|---|
| `LINE` | `Start`, `End` |
| `PATH`, `POLY` | `Points` |
| `DOT` | `At`, `Size` |
| `RING` | `Size` |
| `ARC` | `Size`, `Start`, `End` (angles) |
| `TEXT` | `Text`, `At`, `Size` |

#### Heat and night vision

A sensor is a document in `presets/sensors`. The engine has `mcs:thermal`, `mcs:intensifier_white` and `mcs:intensifier_green`.

- The lens of a hand weapon shows only a heat sensor.
- A thermal sight is a small screen. Write `SensorSize` (the number of pixels) and `"ExitPupil": false`.
- Documents in `thermal` give the heat of blocks and entities.
- For night vision on the head, start from `mcsp:gpnvg`. `Eyepiece.View.Tubes` gives the circles on the screen.
  In a craft it works in the seats where the player looks with his own eyes: see `Eye` in [Seats](#seats).

#### Sights of a craft

`Crew.Camera` is the camera of the craft. `Camera` of a seat is the camera of this seat.

- `Bone` is the eye: a bone without cubes. It looks to -Z. Put it below `gun`, and the sight moves with the gun.
- `AimZoom` is the magnification while the player holds the right mouse button.
- `"Sensors": {"Availability": "toggle"}` lets the player change between the day picture and the sensor.
- `Interface` is a document in `interfaces`: the crosshair, the names of the weapons and the key hints.

```json platforms
"Crew": {
  "Camera": {
    "Views": ["chase", "first"],
    "Bone": "camera",
    "Interface": "tank",
    "FreeLook": true,
    "Chase": { "Bone": "turret", "Distance": 10, "FollowPitch": true },
    "AimZoom": 6,
    "Sensors": { "Availability": "toggle", "Ids": ["mcs:thermal"], "AimZoom": 6 }
  }
}
```

```json interfaces
// data/demo/interfaces/tank.json
{
  "Layers": [
    { "Type": "no_signal" },
    {
      "Type": "gunner",
      "Reticles": { "cannon": "cannon", "coax": "machine_gun" },
      "Keys": [{ "Key": "key.mcs.bind.select_weapon", "Text": "Weapon" }]
    },
    { "Type": "tracks" }
  ]
}
```

An action can change the camera, for example to look from the cab:

```json platforms
"Use": {
  "Actions": [
    {
      "Id": "cab_view",
      "Key": "key.keyboard.c",
      "Label": { "en": "View from the cab" },
      "Do": [{ "Effect": "camera", "Eye": "head", "Interface": "" }]
    }
  ]
}
```

`Crew.Screens` draws a camera or a page on a part of the model, for example a display in the cockpit. Example: `breakline:uh60`.

#### The picture of a remote craft

A weak radio signal breaks the picture of a craft that a player controls from far away. This is so with the goggles, with the handset and
in the onboard view from the map. These keys give the picture its look:

| You want | Write |
|---|---|
| The snow of an analog camera | `Link.Signal.Interference`: `"analog"`. This is the default |
| The wrong blocks of a digital camera | `Link.Signal.Interference`: `"digital"` |
| No interference | `Link.Signal.Interference`: `"none"` |
| More or less interference | `Link.Signal.InterferenceStrength`, 0 to 4. The default is 1. It does not change the link |
| A picture without jerks | `Link.Signal.FreezeStartDistance` with the value of `MaxRange` |
| A picture that stays sharp at each distance and has no jerks | `Crew.Camera.FullResolution`: `true` |
| A picture that distance and blocks do not change | `Link.Signal.CleanFeed`: `true`. Then the default of `Interference` is `"digital"` |

A player in a seat of the craft sees no interference. Without `FullResolution`, a jammer makes jerks also when distance does not. A
digital picture stops for a moment when the signal is weak. With no signal, it stands.

The interference does not touch the interface of the craft. The numbers and the key hints stay sharp.

```json platforms
"Link": {
  "Signal": { "MaxRange": 2500, "FreezeStartDistance": 750, "Interference": "analog", "InterferenceStrength": 1.5 }
}
```

#### A display in the cockpit

A display is a row of `Crew.Screens` with `"Source": "page"`. It draws pages on one side of a bone. The keys make the rest: you write no
mechanism, no joint and no cue.

This display has two pages, a power key and two page keys:

```json platforms
{
  "From": "breakline:uh60",
  "Crew": {
    "Screens": [
      {
        "Bone": "cockpit_mfd_1", "Source": "page", "Face": "south", "Resolution": [338, 248],
        "Pages": ["breakline:pfd", "breakline:eicas"],
        "Cap": {"Position": [0, 0, -0.07], "Cue": "breakline:display_key"},
        "Keys": [
          {"Id": "pfd", "Label": "PFD", "X": 39, "Y": -42, "Legend": {"X": 47, "Y": 6, "Align": "center"}},
          {"Id": "eicas", "Label": "ENG", "X": 78, "Y": -42, "Legend": {"X": 86, "Y": 6, "Align": "center"}},
          {"Id": "power", "Label": "PWR", "X": -44, "Y": -2, "Always": true, "Cap": {"Bone": "rocker_power", "Angle": 9}}
        ],
        "Boot": {"Texture": "breakline:textures/cockpit/startup.png", "Box": [85, 76, 168, 40], "Duration": 3}
      }
    ]
  }
}
```

1. In the model, make one bone with one flat cube for the glass. Its sides have the same shape as `Resolution`. `Face` is the side that the crew sees.
2. Make one bone for each key that moves. Its name is `<bone of the glass>_key_<id of the key>`, or `<bone of the glass>_` and the `Bone` of its `Cap`.
3. Write the pages. The first one is the start page.
4. Write the keys. `X` and `Y` are pixels of the picture. A key of the housing is outside the picture, so its position is less than 0 or more than
   the size.

| Key `Id` | What it does |
|---|---|
| The name of a page | Shows this page |
| `power` | Switches the display on and off. Without this key, the display is always on |
| `range_up`, `range_down` | Changes the range of the map: the states of `Ranges` |
| `bright`, `dim` | Changes the brightness: the states of `Levels` |

| Block | What it gives |
|---|---|
| `Cap` | The part of the model that a press moves, and the cue of the press. The block of the display is for each key that has none of its own. Two keys with one `Bone` share a rocker |
| `Legend` | The caption of a key. With `Pages`, it shows only on these pages |
| `Lamp` | The light of the picture on the crew |
| `Backlight` | The light behind the caps and the housing while the power is on |
| `Boot` | The picture and the time of the start |
| `Menu` | The names of the keys for the player, the seats that can press them, and the states that the power key sets |

To use a display again, write it one time in `presets/screens`. The UH-60 has three displays from one part, and your craft can take the same part:

```json platforms
{
  "From": "breakline:uh60",
  "Crew": {
    "Screens": [
      {"Bone": "cockpit_mfd_1", "From": "breakline:mfd", "Pages": ["breakline:nav", "breakline:map"], "Menu": {"Seats": ["pilot"]}}
    ]
  }
}
```

A row that you write in `Model.Mechanisms` or `Model.Bones` has priority over the row that a key makes. `Press` names a mechanism of your own.
All keys: [presets/screens.md](pack-format/presets/screens.md).

#### A page of a screen

A page is a document in `pages`. It has a list of elements, and a later element is over an earlier one. Name the page in `Pages` of a screen.

```json pages
// data/demo/pages/fuel.json
{
  "Area": [0, 0, 200, 150],
  "Elements": [
    {"Type": "text", "X": 100, "Y": 10, "Align": "center", "Size": 12, "Text": "FUEL", "Color": "#3FD873"},
    {"Type": "box", "X": 20, "Y": 40, "Width": 160, "Height": 20},
    {"Type": "bar", "X": 22, "Y": 42, "Width": 156, "Height": 16, "Grow": "right",
     "Value": {"Of": "fuel_percent"}, "Max": 100, "Color": "#3FD873",
     "Colors": [{"Below": 10, "Color": "#E8463A"}, {"Below": 25, "Color": "#F0D23C"}]},
    {"Type": "number", "X": 100, "Y": 75, "Align": "center", "Size": 14, "Value": {"Of": "fuel_liters"}, "After": " L"},
    {"Type": "list", "X": 20, "Y": 110, "Color": "#F0D23C",
     "Rows": [{"Text": "ENGINE OFF", "When": {"engine_on": false}}, {"Text": "NO FUEL", "When": {"fuel_liters": {"Max": 0}}}]}
  ]
}
```

`Area` gives the units of the page: [left, top, width, height]. All positions are in these units. Give it the same shape as the
`Resolution` of the screen. The font has only capital Latin letters, digits, spaces and `- + % / . # :`.

| `Type` | What it draws |
|---|---|
| `text`, `number` | A fixed text. A number with `Decimals`, `Digits`, `Before` and `After`. `"Wrap": 360` shows a heading of 359.7 as 0. `Clock` shows seconds as 05:30 |
| `bar` | A bar that grows `up`, `down`, `right` or `left` |
| `line`, `box`, `arc` | A line through points, a frame or a full area, a circle or a part of it |
| `needle` | The needle of a dial. `Min` is at the angle `From`, and `Max` is at `To` |
| `list` | Lines of text, for example warnings. Only the lines with a true `When` show, without gaps |
| `instrument` | A full instrument of the mod: `airspeed`, `attitude`, `altimeter`, `climb`, `compass`, `map`, `home_needle` (for a compass) or `home_mark` (for a map) |

`Value` tells what a number is. `Of` is a [variable](#conditions-and-variables) of the craft or a reading of the page. The game multiplies it by `Gain`,
adds `Offset`, and adds the rows of `Plus`. While `When` is false, the number is `Else`.

These readings are only for pages:

| Reading | What it is |
|---|---|
| `heading`, `pitch`, `bank` | Degrees |
| `knots`, `climb` | The speed over the ground in knots. The vertical speed in feet a minute |
| `altitude`, `radar_height` | The height above the sea and above the ground, in feet |
| `rotor`, `torque` | Percent of the full rotor speed and of the full torque |
| `torque_<n>` | The part of engine `n` in the torque of its shaft, percent: `torque_1`, `torque_2`. 100 is a full part |
| `lever`, `fuel_percent` | Percent |
| `home_known`, `home_distance`, `home_bearing` | The place where the craft last stood on the ground: is it known, metres, degrees |
| `home_seconds` | The time to that place at this speed |
| `range` | The range of the map, in blocks |
| `page` | The name of the shown page, without its pack. A page with `From` shows its own elements by it |

`When` and `Colors` also read these names. `Above` and `Below` in `Colors` compare the number of the element itself.
An unknown name stops the load, and the error gives the page and the number of the element.

The Breakline pack has the four pages of the UH-60 in `data/breakline/pages`: `pfd` (flight), `eicas` (engines), `nav` (compass) and `map` (the compass over
the ground). Name them with their pack, for example `breakline:pfd`, or copy one. `Reach` of the instrument `map` is the part of the range that its radius shows.

#### Example: a scope 1-4x with a light reticle

```json presets/parts
// data/demo/presets/parts/optic_vs14.json
{
  "General": { "Label": "VS 1-4x", "Mass": 0.62, "Item": "demo:optic_vs14" },
  "Model": {
    "Bone": "optic_vs14",
    "File": "bedrock/parts/optics/vs14.json",
    "Texture": "textures/optic_vs14.png",
    "HideBones": ["sight_iron_rear", "sight_iron_front"]
  },
  "Use": {
    "Aim": {
      "Bone": "optic_vs14_aim",
      "Distance": 0.03,
      "Duration": 0.18,
      "Zoom": [1, 4],
      "Blur": { "Strength": 32, "Full": 0.37 },
      "Lens": {
        "Ocular": "optic_vs14_ocular",
        "Objective": "optic_vs14_objective",
        "ObjectiveSize": 24,
        "FieldStop": 1,
        "Shape": "GLASS",
        "Distortion": 0.08,
        "Aberration": 0.8,
        "Vignette": 0.3,
        "Dot": {
          "Angle": 0,
          "Color": "#FF2A14",
          "Glow": 0.35,
          "Levels": [[0.1, 0.6], [0.5, 1], [0.85, 2]],
          "Marks": {
            "Unit": "MIL",
            "Fit": { "Zoom": 4, "Units": 12 },
            "Width": 0.05,
            "Rows": [
              { "Shape": "DOT", "At": [0, 0], "Size": 0.12 },
              { "Shape": "LINE", "Start": [1, 0], "End": [4, 0], "Mirror": "X" },
              { "Shape": "LINE", "Start": [0, -1], "End": [0, -6] },
              {
                "Shape": "LINE",
                "Start": [-0.2, -2],
                "End": [0.2, -2],
                "Repeat": [{ "Count": 4, "Step": [0, -1] }]
              }
            ]
          }
        }
      }
    }
  }
}
```

Its item is `data/demo/items/parts/optic_vs14.json`. In the slot of the weapon, write `{"Id": "vs14", "From": "optic_vs14"}`.

#### Example: a red dot sight

```json presets/parts
// data/demo/presets/parts/optic_dot.json
{
  "General": { "Label": "Red Dot", "Mass": 0.39, "Item": "demo:optic_dot" },
  "Model": { "Bone": "optic_dot", "File": "bedrock/parts/optics/dot.json", "Texture": "textures/optic_dot.png" },
  "Use": {
    "Aim": {
      "Bone": "optic_dot_aim",
      "Distance": 0.16,
      "Zoom": 1.5,
      "Lens": {
        "Oculars": ["optic_dot_objective", "optic_dot_ocular"],
        "Objective": "optic_dot_objective",
        "Shape": "GLASS",
        "FieldStop": 1,
        "Window": true,
        "ExitPupil": false,
        "Picture": false,
        "ReticleBlend": "LIGHT",
        "Idle": "NONE",
        "Distortion": 0,
        "Aberration": 0,
        "Vignette": 0,
        "Glint": 0,
        "Dot": {
          "Angle": 0.0667,
          "Color": "#FF1E0F",
          "Levels": [[0.1, 0.7], [0.4, 1], [0.85, 2.2]],
          "Ring": { "Angle": 1.08, "Width": 0.033 }
        }
      }
    }
  }
}
```

#### What needs Java

- A new type of sensor or a new effect of the picture.
- A new layer type of an interface, or a new kind of element or instrument for a page of a screen.
- A new shape of a mark.

## How to make a craft, a weapon or a mine

Each page here is a walkthrough for one kind. It gives a small full document, the bones that the document uses, and the bundled craft
from which the values come. Names of bones, groups, ids and files: [NAMES.md](#names-in-a-pack).
How the parts of a pack work: [PACK-AUTHORING-GUIDE.md](#how-to-make-a-pack).

| Kind | Walkthrough | Bundled craft |
|---|---|---|
| Wheeled vehicle | [wheeled-vehicle.md](#wheeled-vehicle) | mcsp `ural4320`, `typhoon30` |
| Tracked vehicle | [tracked-vehicle.md](#tracked-vehicle) | mcsp `leopard2a6`, breakline `m1a1`, steelkimiros `bmp2m` (drawn crew, hatches and doors) |
| Multirotor drone | [multirotor-drone.md](#multirotor-drone) | fpvdrones `mavic`, `default` |
| Fixed-wing drone | [fixed-wing.md](#fixed-wing-drone) | fpvdrones `orlan10`, `geran2`, `molniya1` (you fly it manually with goggles) |
| Helicopter | [helicopter.md](#helicopter) | breakline `uh60` |
| Hand weapon | [hand-weapon.md](#hand-weapon) | mcsp `m4` (from `rifle_hand`) |
| Mine or charge | [mine.md](#mine-or-charge) | fpvdrones `tm62`, `petal_mine` |

### Steps

A mine is not a craft. Its two files and its steps are in [mine.md](#mine-or-charge). The steps below are for the other kinds.

1. Open the walkthrough of your kind and the bundled craft that it names.
2. Copy the example of the walkthrough to `data/<pack>/platforms/<id>.json`. Change the names, the files and the values.
3. Take each name of a bone, a group and a place from [NAMES.md](#names-in-a-pack). Do not give a second name to a part.
4. Take each key from the reference, [platforms.md](pack-format/platforms.md). Do not guess a key.
5. Use the shared effect sets below. Do not copy the cues of a different craft.
6. Load the game and correct each error.

### Files of a craft

`<pack>` is the id of the pack, and `<id>` is the file name without `.json`.

| File | Content |
|---|---|
| `data/<pack>/platforms/<id>.json` | The craft |
| `data/<pack>/engines/<id>.json`, `gearboxes/<id>.json`, `propulsors/<id>.json` | The parts of the drive. They can also be blocks in the craft |
| `data/<pack>/projectiles/<id>.json` | The rounds of the mounts |
| `data/<pack>/interfaces/<id>.json` | The picture with instruments that `Crew.Camera.Interface` names |
| `data/<pack>/cues/<id>.json`, `cue_sets/<id>.json` | The effects that a cue names with `From`, and lists of them |
| `assets/<pack>/bedrock/<id>.json`, `bedrock/collision/<id>.json` | The drawn model and the collision model |
| `assets/<pack>/textures/entity/<id>.png` | The texture |
| `assets/<pack>/sounds/<id>/ext/<name>.ogg` | The sounds, with one channel |
| `assets/<pack>/models/item/<item>.json` | The item model. If it is absent, the item shows a placeholder |

### Shared effect sets

Write `{"Set": {"From": "mcsp:<id>"}}` as one row of `Effects.Cues`.

| Set | Use it for |
|---|---|
| `wheels_on_ground`, `water_car` | A wheeled vehicle |
| `tracks_on_ground`, `water_armour` | A tracked vehicle |
| `hull_hits`, `wreck` | Each ground vehicle. `wreck` needs the bone `engine` and a [mechanism](#a-burning-wreck) |

`breakline:rotor_wash` is for a helicopter.

### A variant of a craft

Write `"From": "<pack>:<id>"` and only the keys that change:

```json platforms
{
  "From": "mcsp:leopard2a6",
  "General": { "Name": "Leopard 2A6 (training)", "Order": 200, "Icon": {} },
  "Body": { "Hull": { "Health": 1000 } }
}
```

Without `"Icon": {}`, the new item shows a placeholder. The files and the sounds stay in the pack of the parent. A list in your document replaces the list of the parent.
To add rows to the list of the parent, write `"..."` as its first row.
To change one row, write an object with the `Id` of the row: `"Body": {"Collision": {"Groups": {"rest": {"Mass": 850}}}}`.
A name is a map of languages, so `"Name": { "de": "Leopard 2A6" }` adds one language and keeps the others.

### A part with a different model or data

A craft can take a present battery, round, receiver or interface and change it. The part needs no document and no item of its own.
In place of the id, write an object with `From` and the keys that change:

```json platforms
{
  "From": "fpvdrones:default",
  "General": { "Name": "FPV drone (large battery)", "Order": 201, "Icon": {} },
  "Drive": {
    "Batteries": [
      {
        "Id": { "From": "fpvdrones:default", "Capacity": 6600 },
        "Name": "item.fpvdrones.battery",
        "Attach": { "Bone": "battery_mount", "Offset": [0, 2.5, 0] }
      }
    ]
  }
}
```

- For a different look, add `"Model": {"File": "...", "Texture": "..."}` to this object.
- For tape, dirt or a mark, use `Model.Layers`. For a bracket, a bag or a flag with no function, use `Model.Decor`.

All keys that take a changed part, and the limits: [Change a present part](#change-a-present-part).

### Check

- If a file has an error, the game stops. The console and the crash report list each error with its file and its key.
- `/mcs pack reload` reads all documents again in a world, if the game loads the pack from a folder: [Load, test and correct](#load-test-and-correct).
- `"$schema": "<path>/pack-format/schema/platforms.schema.json"` in the document lets an editor show the keys and check them.

## Wheeled vehicle

Copy from: `data/mcsp/platforms/ural4320.json` in the jar of `mcsp` (a truck with six wheels, without weapons).
With a turret, and for water: `data/mcsp/platforms/typhoon30.json` in the jar of `mcsp`.
Steps, files and checks: [README](#how-to-make-a-craft-a-weapon-or-a-mine).

### Bones

| Bone | Model | Use |
|---|---|---|
| `collision` | Collision | The group of the hull, `Group` of the seats |
| `wheel_left1` to `wheel_left3`, `wheel_right1` to `wheel_right3` (1 is the front) | The two models | `Drive.Gear.Wheels[].Bone`, one group for each wheel |
| `camera` | Drawn | `Crew.Camera.Chase.Bone` |
| `seat_driver`, `exit_right` | Drawn | `Bone` and `Exit` of the seat |
| `seat_right_interact` | Collision | The place `seat_right`, where the driver gets in |
| `rear_interact` | Collision | The place `rear`, where a player fills the tank |
| `engine`, `exhaust`, `lamp_left`, `lamp_right` | Drawn | The cues of the smoke, the exhaust and the lamps |
| `door_left`, `door_right` | The two models | The doors |

### Platform: `data/<pack>/platforms/<id>.json`

```json platforms
{
  "General": {
    "Name": {"en": "Ural-4320", "ru": "Урал-4320"}, // a string, or a map of languages
    "Stack": 1,                                     // makes the item
    "Order": 31                                     // place in the section of the pack in the creative tab
  },
  "Model": {
    "File": "bedrock/ural4320.json",
    "Texture": "textures/entity/ural4320_tricolor.png",
    "Bones": []                                     // no bone moves. Without this key, the bones of an aircraft move
  },
  "Link": {"Guidance": "pilotable"},                // a driver controls it, not a route
  "Body": {
    "Collision": {
      "Model": "bedrock/collision/ural4320.json",
      "CenterOfMass": [0, 24, -31],                 // pixels in the model
      "Armor": "mcs:open",                          // armour class of each group without its own class
      "Groups": [                                   // the mass of the craft is the sum of these masses, in kg
        {"Id": "collision", "Bones": ["collision"], "Mass": 4980},
        {"Id": "wheel_left1", "Bones": ["wheel_left1"], "Mass": 300, "Health": 200},
        {"Id": "wheel_right1", "Bones": ["wheel_right1"], "Mass": 300, "Health": 200},
        {"Id": "wheel_left2", "Bones": ["wheel_left2"], "Mass": 300, "Health": 200},
        {"Id": "wheel_right2", "Bones": ["wheel_right2"], "Mass": 300, "Health": 200},
        {"Id": "wheel_left3", "Bones": ["wheel_left3"], "Mass": 300, "Health": 200},
        {"Id": "wheel_right3", "Bones": ["wheel_right3"], "Mass": 300, "Health": 200}
      ]
    },
    "Hull": {"Health": 2000}
  },
  "Crew": {
    "Session": {"RequiresPower": false},            // the vehicle has no battery. Without this key, no player can enter it
    "Camera": {"Views": ["chase", "first"], "Chase": {"Bone": "camera", "Distance": 12, "FollowPitch": true}},
    "Seats": [
      {"Id": "driver", "Bone": "seat_driver", "Exit": "exit_right", "Interact": "seat_right", "Drive": true, "Group": "collision"}
    ]
  },
  "Drive": {
    "Type": "ground",
    "Control": {"AltitudeHold": true, "Mix": {"yaw": [{"Channel": "roll"}, {"Channel": "yaw"}]}}, // the keys A and D steer
    "Propulsion": {
      "Stores": [{"Id": "tank", "Resource": "fuel", "Fuel": "diesel", "Volume": 360, "Initial": 360}], // litres
      "Units": [{
        "Engine": "mcsp:ural4320",                  // engines/<id>.json
        "Gearbox": "mcsp:ural4320",                 // gearboxes/<id>.json
        "Drives": [                                 // one for each id in Gear.Drives
          {"Type": "wheel", "Drive": "fl", "Axis": [0, 0, -1]}, {"Type": "wheel", "Drive": "fr", "Axis": [0, 0, -1]},
          {"Type": "wheel", "Drive": "ml", "Axis": [0, 0, -1]}, {"Type": "wheel", "Drive": "mr", "Axis": [0, 0, -1]},
          {"Type": "wheel", "Drive": "rl", "Axis": [0, 0, -1]}, {"Type": "wheel", "Drive": "rr", "Axis": [0, 0, -1]}
        ]
      }]
    },
    "Gear": {
      "Drives": [{"Id": "fl"}, {"Id": "fr"}, {"Id": "ml"}, {"Id": "mr"}, {"Id": "rl"}, {"Id": "rr"}],
      "Wheels": [                                   // one row for each wheel. The front wheels have Steer
        {"Bone": "wheel_left1", "Radius": 12.075, "Width": 6.9, "Friction": 0.9, "LateralFriction": 0.85, "Drive": "fl",
         "Steer": {"Axis": [0, 1, 0], "Limit": 28},
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [-3.5, 5.5], "Spring": 311900, "Damper": 17400, "MaxForce": 1000000}},
        {"Bone": "wheel_right1", "Radius": 12.075, "Width": 6.9, "Friction": 0.9, "LateralFriction": 0.85, "Drive": "fr",
         "Steer": {"Axis": [0, 1, 0], "Limit": 28},
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [-3.5, 5.5], "Spring": 311900, "Damper": 17400, "MaxForce": 1000000}},
        {"Bone": "wheel_left2", "Radius": 12.075, "Width": 6.9, "Friction": 0.9, "LateralFriction": 0.85, "Drive": "ml",
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [-3.5, 5.5], "Spring": 150000, "Damper": 13000, "MaxForce": 1000000}},
        {"Bone": "wheel_right2", "Radius": 12.075, "Width": 6.9, "Friction": 0.9, "LateralFriction": 0.85, "Drive": "mr",
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [-3.5, 5.5], "Spring": 150000, "Damper": 13000, "MaxForce": 1000000}},
        {"Bone": "wheel_left3", "Radius": 12.075, "Width": 6.9, "Friction": 0.9, "LateralFriction": 0.85, "Drive": "rl",
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [-3.5, 5.5], "Spring": 150000, "Damper": 13000, "MaxForce": 1000000}},
        {"Bone": "wheel_right3", "Radius": 12.075, "Width": 6.9, "Friction": 0.9, "LateralFriction": 0.85, "Drive": "rr",
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [-3.5, 5.5], "Spring": 150000, "Damper": 13000, "MaxForce": 1000000}}
      ],
      "Drivetrain": {
        "Steering": "ackermann",                    // the front wheels turn
        "MaxSpeed": 23.6,                           // blocks per second
        "Acceleration": 3.0,                        // blocks per second squared
        "Brake": 6,                                 // blocks per second squared
        "SteerTime": 0.9                            // seconds from the centre to the limit
      }
    }
  },
  "Weapons": {"Attack": ["mcs:attack_wrench"]},     // a player picks the vehicle up only with a wrench
  "Use": {
    "InteractZones": [
      {"Id": "seat_right", "Trigger": "hover", "Rows": []}, // the row to get in comes from Interact of the seat
      {"Id": "rear", "Trigger": "hover", "Rows": ["mcs:fuel", "mcs:pickup_wrench"]}
    ]
  }
}
```

The bundled Ural has more parts: the bed, the doors, tyres with air, anti-roll bars, a differential, lamps and cues.
Its full mass is 8050 kg.

For a car with mine protection, add `Body.Hull.BlastResistance`. The bundled Typhoon-VDV and Ural have 8 kg:
[Mass, armour and health](#mass-armour-and-health).
To let a mine break the wheels and the doors off, add `Detach` with `BlastImpulse` to their rows.
To let a blow of another craft break a door off, add `ImpactImpulse` to its `Detach`:
[Parts that come off](#parts-that-come-off).

### Engine: `data/<pack>/engines/<id>.json`

```json engines
{
  "From": "mcsp:kamaz650",                          // start from this engine and change the differences
  "Drive": {"Power": 177, "Revs": {"Max": 2100, "Idle": 600, "PeakTorque": 1300}}, // kW, turns per minute
  "Timing": {"StartDuration": 2.0, "StopDuration": 4.4} // seconds
}
```

Copy from: `data/mcsp/engines/ural4320.json` in the jar of `mcsp`. Its `Effects.Sounds` is the sound of the engine.
A full engine without `From`: `data/mcsp/engines/kamaz650.json` in the jar of `mcsp`.

### Gearbox: `data/<pack>/gearboxes/<id>.json`

```json gearboxes
{
  "Ratios": [5.62, 2.89, 1.64, 1.00, 0.724],        // the gears to the front
  "Reverse": 5.30,
  "FinalDrive": 9.72,
  "UpShift": [1900, 1900, 1900, 1900, 1900],        // turns per minute, for each gear
  "DownShift": [0, 730, 770, 810, 850],             // turns per minute, for each gear
  "Converter": {"StallRatio": 1.0}                  // replaces a clutch
}
```

Copy from: `data/mcsp/gearboxes/ural4320.json` in the jar of `mcsp`. It also has `LowRange` and `Gate`, the path of the lever.

## Tracked vehicle

Copy from: `data/mcsp/platforms/leopard2a6.json` in the jar of `mcsp` (a tank with a turret, a cannon and a second gun).
Two more tanks: `data/breakline/platforms/m1a1.json` in the jar of `breakline` and
`data/ww2/platforms/panzer4.json` in the jar of `ww2`. Steps, files and checks: [README](#how-to-make-a-craft-a-weapon-or-a-mine).

### Bones

| Bone | Model | Use |
|---|---|---|
| `collision` | Collision | The group of the hull, `Module.Group` of the engine |
| `turret`, `gun` | The two models | The `joint` rows in `Model.Bones`, `Lay` of the seat, `FireControl` |
| `barrel` | The two models | The group of the barrel |
| `firepos`, `firepos_mg` | Drawn | The muzzles: `Attach.Bone` and `FirePosition` of a mount point |
| `sprocket_left`, `wheel_left1` to `wheel_left7`, `idler_left`, and the same for `right` | The two models | `Drive.Gear.Wheels[].Bone`, `Belts[].Wheels` |
| `track_line_left`, `track_line_right` | Drawn | `Belts[].LinkBone`, the group of the track |
| `seat_commander`, `exit_commander` | Drawn | `Bone` and `Exit` of the seat |
| `hatch_interact`, `rear_interact`, `deck_interact`, `tow_front_interact`, `tow_rear_interact` | Collision | The places `hatch`, `rear`, `deck`, `tow_front`, `tow_rear` |
| `engine`, `exhaust_left`, `exhaust_right`, `lamp_left`, `stop_left` | Drawn | The cues of the smoke, the exhaust and the lamps |

### Platform: `data/<pack>/platforms/<id>.json`

```json platforms
{
  "General": {"Name": "Leopard 2A6", "Stack": 1, "Order": 10},
  "Model": {
    "File": "bedrock/leopard2a6.json",
    "Texture": "textures/entity/leopard2a6_camo.png",
    "Bones": [                                      // a joint with Body is a separate body in the physics
      {"Bone": "turret", "Motion": "joint", "Drive": [], "Axis": [0.0, 1.0, 0.0], "Body": true,
       "Joint": {"Style": "revolute", "Axis": [0.0, 1.0, 0.0], "Continuous": true, "MaxRate": 40.0,
                 "MaxAcceleration": 200.0, "MaxTorque": 400000.0, "Stiffness": 160000000.0, "Damping": 3200000.0}},
      {"Bone": "gun", "Motion": "joint", "Drive": [], "Axis": [1.0, 0.0, 0.0], "Body": true,
       "Joint": {"Style": "revolute", "Axis": [1.0, 0.0, 0.0], "MinAngle": -9.0, "MaxAngle": 20.0, "MaxRate": 25.0,
                 "MaxAcceleration": 125.0, "MaxTorque": 300000.0, "Stiffness": 100000000.0, "Damping": 2000000.0}}
    ]
  },
  "Link": {"Guidance": "pilotable"},                // a driver controls it, not a route
  "Body": {
    "Collision": {
      "Model": "bedrock/collision/leopard2a6.json",
      "CenterOfMass": [0, 20.0, 11.6],
      "Armor": "mcs:mbt",
      "Groups": [                                   // Damage is the share of the damage that the hull also takes
        {"Id": "collision", "Bones": ["collision"], "Mass": 35390},
        {"Id": "turret", "Bones": ["turret"], "Mass": 15600, "Health": 1500, "Damage": 0.6},
        {"Id": "gun", "Bones": ["gun"], "Mass": 562.6, "Health": 800, "Damage": 0.6},
        {"Id": "barrel", "Bones": ["barrel"], "Mass": 449, "Armor": "mcs:ifv"},
        {"Id": "track_line_left", "Bones": ["track_line_left"], "Health": 800, "Damage": 0.6},
        {"Id": "track_line_right", "Bones": ["track_line_right"], "Health": 800, "Damage": 0.6},
        {"Id": "sprocket_left", "Bones": ["sprocket_left"], "Mass": 250},
        {"Id": "wheel_left1", "Bones": ["wheel_left1"], "Mass": 180},
        {"Id": "wheel_left2", "Bones": ["wheel_left2"], "Mass": 180},
        {"Id": "idler_left", "Bones": ["idler_left"], "Mass": 350},
        {"Id": "sprocket_right", "Bones": ["sprocket_right"], "Mass": 250},
        {"Id": "wheel_right1", "Bones": ["wheel_right1"], "Mass": 180},
        {"Id": "wheel_right2", "Bones": ["wheel_right2"], "Mass": 180},
        {"Id": "idler_right", "Bones": ["idler_right"], "Mass": 350}
      ]
    },
    "Hull": {"Health": 4000},
    "Water": {"Density": 7850}                      // steel, in kg/m3: the tank does not float
  },
  "Crew": {
    "Session": {"RequiresPower": false},            // the vehicle has no battery. Without this key, no player can enter it
    "Camera": {"Views": ["chase", "first"], "Interface": "mcsp:leopard2a6", "Chase": {"Bone": "turret", "Distance": 10, "FollowPitch": true}},
    "Seats": [
      {"Id": "commander", "Bone": "seat_commander", "Exit": "exit_commander", "Interact": "hatch", "Drive": true,
       "Mounts": ["cannon"],                        // the weapons of this seat
       "Lay": {"YawBone": "turret", "PitchBone": "gun"}, "Group": "turret"}
    ]
  },
  "Drive": {
    "Type": "ground",
    "Control": {"AltitudeHold": true, "Mix": {"yaw": [{"Channel": "roll"}, {"Channel": "yaw"}]}}, // the keys A and D steer
    "Propulsion": {
      "Stores": [{"Id": "tank", "Resource": "fuel", "Fuel": "diesel", "Volume": 1160, "Initial": 1160}], // litres
      "Units": [{
        "Module": {"Group": "collision", "Health": 2000}, // the engine takes damage as a part of this group
        "Engine": "mcsp:mtu_mb873",
        "Gearbox": "mcsp:hswl354",
        "Drives": [{"Type": "track", "Drive": "left", "Axis": [0, 0, -1]}, {"Type": "track", "Drive": "right", "Axis": [0, 0, -1]}]
      }]
    },
    "Gear": {
      "Drives": [{"Id": "left"}, {"Id": "right"}],
      "Wheels": [                                   // the bundled Leopard has seven road wheels on each side
        {"Bone": "sprocket_left", "Radius": 5.5, "Suspension": {"Style": "rigid"}, "Friction": 0.9},
        {"Bone": "wheel_left1", "Radius": 6.5, "Friction": 0.9,
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [-0.75, 7.0], "Spring": 320000, "Damper": 27000, "MaxForce": 1000000}},
        {"Bone": "wheel_left2", "Radius": 6.5, "Friction": 0.9,
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [-0.75, 7.0], "Spring": 320000, "Damper": 27000, "MaxForce": 1000000}},
        {"Bone": "idler_left", "Radius": 5.5, "Suspension": {"Style": "rigid"}, "Friction": 0.9},
        {"Bone": "sprocket_right", "Radius": 5.5, "Suspension": {"Style": "rigid"}, "Friction": 0.9},
        {"Bone": "wheel_right1", "Radius": 6.5, "Friction": 0.9,
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [-0.75, 7.0], "Spring": 320000, "Damper": 27000, "MaxForce": 1000000}},
        {"Bone": "wheel_right2", "Radius": 6.5, "Friction": 0.9,
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [-0.75, 7.0], "Spring": 320000, "Damper": 27000, "MaxForce": 1000000}},
        {"Bone": "idler_right", "Radius": 5.5, "Suspension": {"Style": "rigid"}, "Friction": 0.9}
      ],
      "Belts": [                                    // from the rear wheel, along the ground, to the front wheel
        {"Drive": "left", "Wheels": ["idler_left", "wheel_left2", "wheel_left1", "sprocket_left"],
         "Thickness": 1.4, "LinkBone": "track_line_left", "LinkPitch": 4, "Sag": 0},
        {"Drive": "right", "Wheels": ["idler_right", "wheel_right2", "wheel_right1", "sprocket_right"],
         "Thickness": 1.4, "LinkBone": "track_line_right", "LinkPitch": 4, "Sag": 0}
      ],
      "Drivetrain": {
        "Steering": "skid",                         // the two tracks have different speeds in a turn
        "MaxSpeed": 19,                             // blocks per second
        "PivotSpeed": 1.8,                          // blocks per second, for a turn in place
        "Acceleration": 3,
        "Brake": 6,
        "SteerTime": 1.5
      }
    }
  },
  "Weapons": {
    "Attack": ["mcs:attack_wrench"],                // a player picks the tank up only with a wrench
    "Mounts": [{
      "Id": "cannon",
      "Projectile": ["mcsp:120mm_dm11", "mcsp:120mm_dm53"], // projectiles/<id>.json
      "Points": [{"Id": "cannon", "Attach": {"Bone": "firepos"}, "FirePosition": "firepos", "Magazine": {"Capacity": 42}, "Load": "rear"}],
      "Release": "operator",                        // the round starts at the muzzle that the player sees
      "Launch": {"Energy": 855000.0, "Recoil": 20900.0}, // joules, newton seconds
      "RateOfFire": 10                              // rounds per minute
    }],
    "FireControl": [{"Mount": "cannon", "TurretBone": "turret", "GunBone": "gun"}]
  },
  "Use": {
    "InteractZones": [
      {"Id": "hatch", "Trigger": "hover", "Rows": ["mcs:lock"]}, // the row to get in comes from Interact of the seat
      {"Id": "rear", "Trigger": "hover", "Rows": ["mcs:magazine", "mcs:fuel", "mcs:pickup_wrench"]}
    ]
  }
}
```

The bundled Leopard has more parts: a second gun, ammunition belts, a thermal sight, two seats on the deck and lamps.
It also has bags that swing and the cues of the tracks.

A mine can tear a track and take road wheels off. For this, add one row for the tracks and one row for the road wheels to
`Model.Bones`. Each tracked vehicle of the pack `mcsp` has these rows: [A track that tears](#a-track-that-tears).

## Multirotor drone

Copy from: `data/fpvdrones/platforms/mavic.json` in the jar of `fpvdrones` (a camera drone that holds its position).
A drone for fast manual flight: `data/fpvdrones/platforms/default.json` in the jar of `fpvdrones`.
Steps, files and checks: [README](#how-to-make-a-craft-a-weapon-or-a-mine).

### Bones

| Bone | Model | Use |
|---|---|---|
| `vintrightfront`, `vintleftfront`, `vintleftback`, `vintrightback` | The two models | `Drive.Propellers.Mounts[].Bone`, `Bone` of a drive |
| `vintrightfrontblur` and the same for the other propellers | Drawn | The disc of a propeller that turns |
| `camera_pos` | Drawn | `Crew.Camera.Bone`: the eye. The bundled Mavic has the old name `camera_block_Y` |
| `battery_mount` | Drawn | `Drive.Batteries[].Attach.Bone`. The installed battery is the group `battery` |
| `payload_mount` | Drawn | `Attach.Bone` of a mount point for the load |
| `body_interact` | Collision | The place `body` |

If `Drive.Type` is absent, the craft is a multirotor.

### Platform: `data/<pack>/platforms/<id>.json`

```json platforms
{
  "General": {"Name": "DJI Mavic 3 Pro", "Stack": 1, "Order": 50, "ItemId": "mavic_drone"}, // ItemId: the id of the item, if it is not the file name
  "Model": {
    "File": "bedrock/dji_mavic_3pro.json",          // the collision model is bedrock/collision/dji_mavic_3pro.json
    "Texture": "textures/entity/dji_mavic_3pro.png",
    "Render": {"PropellerBlur": true}
  },
  "Link": {
    "Signal": {"CleanFeed": true},                  // the picture has no noise
    "Autonomy": {"Hover": true, "ReturnHome": true}, // what the drone does when no player controls it
    "Failsafe": {"Reaction": "hold"},               // what the drone does when the link is lost
    "Receivers": [{"Device": "fpvdrones:handset_receiver"}] // devices/<id>.json: the remotes that can connect
  },
  "Body": {
    "Physics": {"DragCoefficient": 0.2, "Mass": 1.23, "Gyration": [0.09, 0.12, 0.09]},
    "Collision": {
      "CenterOfMass": [0, 1.25, 0.75],              // pixels in the model
      "Groups": [
        {"Id": "battery", "Bones": ["battery"], "Mass": 0.34, "Material": "plastic"},
        {"Id": "rest", "Bones": [], "Mass": 0.2825} // no Bones: the rest of the drone
      ]
    },
    "Hull": {"Health": 100},
    "Water": {"Density": 2000}
  },
  "Drive": {
    "Control": {"SelfLevel": true, "AltitudeHold": true},
    "Batteries": [{"Id": "fpvdrones:dji", "Name": "item.fpvdrones.battery_dji",
                   "Attach": {"Bone": "battery_mount", "Offset": [0, 0, 0], "Rotation": [0, 180, 0], "Scale": 1.0}}],
    "Propellers": {"Mounts": [                      // each propeller can break
      {"Id": "vintrightfront", "Bone": "vintrightfront"}, {"Id": "vintleftfront", "Bone": "vintleftfront"},
      {"Id": "vintleftback", "Bone": "vintleftback"}, {"Id": "vintrightback", "Bone": "vintrightback"}]},
    "Propulsion": {
      "Stores": [{"Id": "pack", "Resource": "battery", "Slot": true}], // the installed battery
      "Units": [                                    // one motor and one propeller. Spin alternates
        {"Engine": "fpvdrones:mavic_motor", "Spin": 1, "Drives": [{"From": "fpvdrones:dji_9453f", "Bone": "vintrightfront"}]},
        {"Engine": "fpvdrones:mavic_motor", "Spin": -1, "Drives": [{"From": "fpvdrones:dji_9453f", "Bone": "vintleftfront"}]},
        {"Engine": "fpvdrones:mavic_motor", "Spin": 1, "Drives": [{"From": "fpvdrones:dji_9453f", "Bone": "vintleftback"}]},
        {"Engine": "fpvdrones:mavic_motor", "Spin": -1, "Drives": [{"From": "fpvdrones:dji_9453f", "Bone": "vintrightback"}]}
      ]
    }
  },
  "Crew": {
    "Callsign": "MAVIC",                            // the name on the screen of the pilot
    "Camera": {"FieldOfView": 0, "Interface": "fpvdrones:mavic", "Gimbal": true, "Bone": "camera_block_Y",
               "FullResolution": true, "HidesPropellers": true} // FieldOfView 0 uses the setting of the player
  },
  "Use": {
    "InteractZones": [{"Id": "body", "Label": {"en": "Body", "ru": "Корпус"},
                       "Rows": ["mcs:battery", "mcs:remote", "mcs:goggles", "mcs:rounds", "mcs:pod", "mcs:pickup"]}]
  }
}
```

The bundled Mavic also has the sounds of the motors and two mounts for grenades (`Weapons`).
The bracket of the grenades is a row of `Model.Decor`, which shows while a grenade is loaded: [Decor](#decor).

### The drone in the wind

The drone needs no key for the wind. A small `Mass` of the groups and a large `DragCoefficient` make it shake and drift more.
In the angle mode it leans against the wind. How to test it: [Craft in the wind](#craft-in-the-wind).

### Motor: `data/<pack>/engines/<id>.json`

```json engines
{
  "Type": "electric",
  "Drive": {"SpeedConstant": 700, "Revs": {"Max": 12000}, "Store": "pack"}, // turns per minute for each volt; the store that gives the power
  "Electric": {"Resistance": 150, "NoLoadCurrent": 0.4, "MaxCurrent": 8},    // milliohms, amperes, amperes
  "Effects": {"Heat": 55}                                                    // degrees Celsius, for a seeker
}
```

Copy from: `data/fpvdrones/engines/mavic_motor.json` in the jar of `fpvdrones`.

### Propeller: `data/<pack>/propulsors/<id>.json`

```json propulsors
{
  "Type": "propeller",
  "Axis": [0, 1, 0],
  "RotorDiameter": 238.76,                          // mm
  "BladePitch": 134.62,                             // mm
  "ThrustCoefficient": 0.11,
  "PowerCoefficient": 0.045,
  "ZeroThrustAdvance": 0.72,
  "Mass": 0.0085                                    // kg
}
```

Copy from: `data/fpvdrones/propulsors/dji_9453f.json` in the jar of `fpvdrones`.

## Fixed-wing drone

Copy from: `data/fpvdrones/platforms/orlan10.json` in the jar of `fpvdrones` (a camera drone with a route, a ramp and a parachute). A
drone that hits its target: `data/fpvdrones/platforms/geran2.json` in the jar of `fpvdrones`. A wing that a player flies manually
with goggles and a remote: `platforms/molniya1.json` in the same pack ([below](#an-fpv-drone-with-a-wing)). Steps, files and checks:
[README](#how-to-make-a-craft-a-weapon-or-a-mine).

### Bones

| Bone | Model | Use |
|---|---|---|
| `rotor` | Drawn | The `turn` row in `Model.Bones`, the drive of the propeller |
| `rotorblur` | Drawn | The blur disc of a propeller in `Drive.Propellers.Mounts` ([below](#an-fpv-drone-with-a-wing)) |
| `rotor_blur` | Drawn | The blur disc of a craft without `Drive.Propellers`, such as `orlan10` |
| `camera` | Drawn | The `joint` row of the camera, `YawBone` of the remote seat |
| `camera_pos` | Drawn | `Crew.Camera.Bone`: the eye |
| `wing_left`, `wing_right`, `stab` | Collision | `Drive.Surfaces[].Bone`, one group for each |
| `corpus` | Collision | The place `service` |

### Platform: `data/<pack>/platforms/<id>.json`

```json platforms
{
  "General": {"Name": "Orlan-10", "Stack": 1, "Order": 100, "ItemId": "orlan10_drone", "Role": "recon"},
  "Model": {
    "File": "bedrock/orlan.json",
    "Texture": "textures/entity/orlan.png",
    "Bones": [
      {"Bone": "rotor", "Motion": "turn", "Drive": [{"Channel": "rotor_angle", "Gain": 1.0}], "Axis": [0.0, 0.0, 1.0], "RotationGain": 1.0},
      {"Bone": "camera", "Motion": "joint", "Drive": [], "Axis": [0.0, 1.0, 0.0],
       "Joint": {"Style": "revolute", "Axis": [0.0, 1.0, 0.0], "Continuous": true, "MaxRate": 360.0, "MaxAcceleration": 3600.0}}
    ]
  },
  "Link": {
    "CrossSection": 0.1,                            // how large the drone is for a radar, in square metres
    "Guidance": "pilotable",
    "Signal": {"MaxRange": 1500, "FreezeStartDistance": 450, "Interference": "digital"} // distances in blocks
  },
  "Drive": {
    "Type": "wing",
    "Propulsion": {
      "Stores": [{"Id": "tank", "Resource": "fuel", "Fuel": "petrol", "Volume": 3}], // litres
      "Units": [{
        "Engine": {"Type": "piston", "Drive": {"Power": 5.2, "Revs": {"Max": 7400, "Idle": 1500}, "Store": "tank"}}, // kW, turns per minute
        "Drives": [{"Type": "propeller", "Bone": "rotor", "Axis": [0, 0, -1], "RotorDiameter": 508, "BladePitch": 254}] // mm
      }]
    },
    "Surfaces": [                                   // At: pixels, X as in the model file. Area: square metres. Incidence: degrees
      {"At": [-13.27, 7.25, -7.63], "Bone": "wing_right", "Area": 0.675, "AspectRatio": 8.15, "Incidence": 2, "Controls": [{"Channel": "roll", "Gain": -1.0}]},
      {"At": [13.27, 7.25, -7.63], "Bone": "wing_left", "Area": 0.675, "AspectRatio": 8.15, "Incidence": 2, "Controls": [{"Channel": "roll", "Gain": 1.0}]},
      {"At": [0, 5.25, 12.88], "Bone": "stab", "Area": 0.33, "AspectRatio": 4.2, "Incidence": -0.5, "Controls": [{"Channel": "pitch", "Gain": -1.0}]},
      {"At": [0, 9, 14], "Span": [0, 1, 0], "Area": 0.13, "AspectRatio": 1.5, "Controls": [{"Channel": "yaw", "Gain": -1.0}]}
    ],
    "Flight": {                                     // the autopilot
      "CruiseSpeed": 18, "TerminalSpeed": 18,       // blocks per second
      "MaxBank": 35.0, "MaxTurnRate": 40, "MaxPitch": 25.0, // degrees, degrees per second, degrees
      "ClimbHeight": 60.0, "ClimbPitch": 10.0       // blocks, degrees
    }
  },
  "Body": {
    "Collision": {
      "Model": "bedrock/collision/orlan.json",
      "CenterOfMass": [0, 5.5, -8],
      "Pivot": [0, 3.84, 11],                       // the point of the model that is the position of the drone, in pixels
      "Groups": [
        {"Id": "wing_left", "Bones": ["wing_left"], "Health": 50},
        {"Id": "wing_right", "Bones": ["wing_right"], "Health": 50},
        {"Id": "stab", "Bones": ["stab"], "Health": 30},
        {"Id": "rest", "Bones": [], "Mass": 16.5}   // no Bones: the rest of the drone
      ]
    },
    "Hull": {"Health": 200},
    "Physics": {"DragCoefficient": 0.08}
  },
  "Crew": {
    "Camera": {"FieldOfView": 55, "Interface": "fpvdrones:orlan10", "Gimbal": true, "Bone": "camera_pos", "FreeLook": true,
               "GimbalLimits": {"YawLeft": 180, "YawRight": 180, "PitchUp": 50, "PitchDown": 90}},
    "Seats": [{"Id": "operator", "Access": "remote", "Drive": true, "Lay": {"YawBone": "camera"}}] // the pilot is not in the drone
  },
  "Use": {
    "InteractZones": [{"Id": "service", "Label": {"en": "Fuselage", "ru": "Фюзеляж"}, "Bone": "corpus", "Rows": ["mcs:fuel", "mcs:planner", "mcs:pickup"]}]
  }
}
```

The bundled Orlan has more parts: the sound of the engine, a thermal sensor, zoom stops and a parachute.
The parachute is a mechanism, a surface with `Deploy`, an action and `Flight.Landing`.

### An FPV drone with a wing

`fpvdrones:molniya1` has a wing, but only a player flies it, with the goggles and the remote of the FPV drone.
It carries a round on `payload_mount`. It uses a present battery and a present round, each with a different model or texture.

```json platforms
{
  "From": "fpvdrones:molniya1",
  "General": {"Name": {"en": "Molniya-1 (training)", "ru": "Молния-1 (учебная)"}, "Order": 210, "Icon": {}},
  "Link": {
    "Guidance": "pilot_only",                         // no route and no autopilot
    "Receivers": [{"Device": "receiver"}]             // the remote and the goggles of the FPV drone
  },
  "Drive": {
    "Type": "wing",
    "Rates": {                                        // throttle, yaw, pitch, roll
      "ControlRate": [1.0, 0.25, 0.7, 1.15],
      "SuperRate": [0.7, 0.0, 0.0, 0.0]
    },
    "Propellers": {
      "FullSpin": 4500,                               // rpm: the disc replaces the blades at 55 % of it
      "FullSound": 1700,                              // the motor is fully loud from this rpm
      "Mounts": [{"Id": "rotor", "Bone": "rotor"}]
    },
    "Flight": {"WarheadPower": 0}                     // the round on the mount is the only charge
  }
}
```

- The craft has the defaults of the FPV drone. It needs power, and it falls when the link is lost.
- Without `DirectSurfaces`, the sticks and the mouse give turn rates (`Drive.Rates`). A free stick keeps the attitude.
- With `"Drive": {"Control": {"SelfLevel": true}}` the sticks give angles. The craft goes back to level flight when the stick is free.
- A `ControlRate` of 1 with a `SuperRate` of 0 gives 200 degrees per second at full stick. Always write `SuperRate`:
  its default for yaw, pitch and roll is 0.67, and this gives three times the rate at full stick.
- Do not use more than the wing can do, because it then stalls.
- Do not write `ClimbHeight` and the other keys of `Flight` for a route or a landing. Nothing reads them on this craft.
  With `SelfLevel`, the sticks read `CruiseSpeed`, `MaxBank`, `MaxPitch`, `MaxRollRate`, `MaxPitchRate` and `MaxTurnRate`.
- To launch from the ramp, the pilot starts the motor and moves the throttle up to `PilotThrottle` of the `launch` function.
  The [reference](pack-format/objects.md) has the default. If the throttle is already there, the start of the motor launches the craft.
- A ramp takes only the crafts in its `Accepts`. To add your craft to `fpvdrones:ramp`, write a [patch](#how-to-change-a-document-of-a-different-pack).
  A patch cannot change one row of `Use.Functions`. Copy the row `launch` from `data/fpvdrones/objects/ramp.json` in the jar of
  FPV Drones. Write the full id of each craft in it, such as `fpvdrones:fp1`, and add the id of your craft.
- Its battery is the battery of the FPV drone with a different model: [Change a present part](#change-a-present-part).
- The mount `payload` takes the TM-62 without its fuze and with a tape, in the same way.
- Give the propeller its own collision bone and a row in `Drive.Propellers.Mounts`. It then breaks and comes off as a propeller
  of the FPV drone. It turns about the `Axis` of its drive, so it needs no row in `Model.Bones`.
- Give the propeller a blur disc: a flat cube in the bone `rotorblur`, across the shaft, with a face on each side.
  Set `Model.Render.PropellerBlur` to `true`. The disc replaces the full bone `rotor`, so put the hub in `rotorblur` too.
- A flap that is 2 pixels deep moves less than one pixel at its real angle. Give its row in `Model.Bones` a larger `RotationGain`.
- The game draws one side of a face, but Blockbench can show both sides. Give each thin part, such as a blade, a face on each side.
- Write the place of the motor in `At` of `Sounds`. If `At` is absent, the sound comes from the pivot of the craft.
  Make `Radius` larger than the distance from the camera to the motor. The pilot then hears the motor from all sides.
- To use the motor sound of a different craft, start the engine from its engine with `"From"`. Then write one `PitchCurve` point for each
  throttle step, at the rpm of your motor. A curve that ends below the rpm of the flight gives one tone all the time.

#### Sticks that move the surfaces

With `"Drive": {"Control": {"DirectSurfaces": {}}}` no stabiliser holds the wing. The sticks and the mouse move the ailerons,
the elevator and the rudder, and the air turns the nose. The controls are soft at a low speed and hard at a high speed.
The Molniya-1 and the FP-1 fly in this way. The key needs a craft that a pilot steers with the sticks:

- `"Guidance": "pilot_only"`, as the Molniya-1.
- `"Guidance": "pilotable"` with the `ControlScheme` `stick`, as the FP-1. The mode works only while the pilot flies.
  On a route, and after the pilot lets the craft go, the autopilot holds it as before.

A craft that flies to a marked point (Lancet-51) or on a route while the operator turns the camera (Orlan-10) has no such stick.

```json platforms
{
  "From": "fpvdrones:molniya1",
  "General": {"Name": {"en": "Molniya-1 (slow)", "ru": "Молния-1 (медленная)"}, "Order": 211},
  "Drive": {
    "Control": {
      "DirectSurfaces": {"TrimSpeed": 20, "SpeedLift": 0.1, "Damping": 3},
      "Stick": {"Centre": {}}                         // the mouse is a stick on a spring
    }
  }
}
```

- `TrimSpeed` is the speed, in blocks per second, at which the craft flies level with a free stick. The game finds the elevator for it,
  with a round and without one. If the key is absent, it is the speed of the best glide.
- `SpeedLift` is how much a higher speed lifts the craft. If the nose goes too high after the launch ramp, which gives about 40 blocks per second,
  decrease it. If the craft stays in a dive for too long, increase it.
- `RollTravel`, `PitchTravel` and `YawTravel` are the share of the travel that a full stick uses. A heavy craft turns too fast with 1.
  The autopilot keeps the full travel. Do not decrease `MaxDeflection` for this, because it also makes the autopilot weaker.
- `Damping` is how strongly the surfaces brake a turn that the stick does not ask.
- `GustHold` is how much of the turn of a gust the surfaces hold back. With 0, a wind rocks the craft strongly. A heavy craft needs
  about 0.7. In still air the key does nothing.
- `Drive.Rates` and `SelfLevel` do not apply. The `MaxDeflection` of a surface sets how fast the craft turns.
- Put the centre of mass ahead of the neutral point, with a round and without one. If you do not, the craft falls over.
- The trim uses a part of the stick travel. If the pull is weak, increase `MaxDeflection` of the elevator.
- If a free craft goes into a spiral, turn each wing tip up by one or two degrees with the `Span` of the wing surfaces.
- To let the pilot hear the air, add a cue: [The sound of the air](#the-sound-of-the-air).
- To hold the height at less throttle, decrease `ZeroDrag` of the surfaces or `Body.Physics.DragCoefficient`.

### A moving target

For a drone with a target that the player selects, see `platforms/lancet51.json` in the FPV Drones pack.
It sets `Drive.Flight.Manual.ControlScheme` to `click_designate`.
When the player confirms the dive, the drone turns ahead of a moving entity.
It follows the horizontal movement of the entity. A point on a block stays fixed.
The layer `detector` also has the look of the frames: `Color`, `Outline`, `Thickness`, `Corner` (0.5 is a closed frame) and `Margin`.
`"Shape": "box"` makes each frame as wide and as high as the vehicle looks. The default is `square`.
With both `vector` and `detector` layers, a lock keeps the cross and four lines.
The brackets around the selected craft replace the large square.
After confirmation, a temporary loss of sight keeps the lock. From high above, the drone approaches
the top of a ground craft.

### A wing in the wind

A wing needs no key for the wind. The gusts press on each row of `Drive.Surfaces`, so a light craft with large wings rolls the most.

- `Drive.Flight.CruiseSpeed` is the speed through the air. Make it larger than the wind in which the craft must fly.
- A head wind uses more fuel for the same way, and a tail wind uses less. Give the tank a reserve.
- How to test it: [Craft in the wind](#craft-in-the-wind).

### A wing with its engine off

An engine that is off takes the thrust, not the control. A wing in the air that a route or a pilot steers glides.

- The autopilot holds the path at the best glide or below it. Each metre per second above the best glide speed permits 3 degrees more.
- The game calculates the best glide from `Drive.Surfaces`, `Body.Physics.DragCoefficient` and the mass. There is no key for it.
- The craft does not climb on its own power and does not go round. It flies its route, its circle, its dive and its landing.
- On the ground, with its control lost, or with no pilot at the sticks of a craft that only a player flies, nothing steers it.
- In rising air, for example a [thermal](#thermals), the craft can keep or gain height.

### A glider

A wing with no `Drive.Propulsion` is a glider. It needs no fuel. This one is the Orlan-10 without its engine:

```json platforms
{
  "From": "fpvdrones:orlan10",
  "General": { "Name": { "en": "Glider" }, "Short": { "en": "Glider" }, "ItemId": "glider" },
  "Drive": { "Propulsion": null }
}
```

- A launch ramp starts it. Put the id of the glider in `Accepts` of the `launch` function of the ramp ([objects.md](pack-format/objects.md)).
- Do not give a glider `Drive.Flight.GroundLaunch`. That key starts a craft with its engine, so the pack does not load.
  If the parent has the key, remove it with `"GroundLaunch": null`.

## Helicopter

Copy from: `data/breakline/platforms/uh60.json` in the jar of `breakline` (UH-60, with a crew and screens in the cockpit).
Steps, files and checks: [README](#how-to-make-a-craft-a-weapon-or-a-mine).

### The order of work

A helicopter needs no Java. Do these steps in this order, and load the game after each one.

1. Make the two models with the bones of [Bones](#bones-5). Start with the hull, the two rotors and the wheels.
2. Copy the platform document below. Change `File`, `Texture`, `CenterOfMass`, the `At` of the two rotors and the masses.
3. Copy the main engine. The helicopter must stand, start and hover before you add more.
4. Set [how it flies](#how-it-flies).
5. Add [the second engine](#two-engines), [the blades](#blades) and [the crew](#a-craft-that-falls).
6. Add [the screens](#screens) and [the sound and the dust](#sound-and-dust).

A helicopter has one main rotor and one tail rotor, or [two main rotors](#two-main-rotors). Other layouts need Java.

### Bones

| Bone | Model | Use |
|---|---|---|
| `rotor`, `rotor_tail` | The two models | The `turn` rows in `Model.Bones`, the drives of the two units |
| `wheel_left1`, `wheel_right1`, `wheel_tail` | The two models | `Drive.Gear.Wheels[].Bone`, one group for each wheel |
| `arm_tail`, `strut_tail` | Drawn | `Arm` and `Strut.Bone` of the suspension of the tail wheel |
| `collision`, `engine_left`, `engine_right`, `cabin` | Collision | The groups. `cabin` is also `Group` of the seats |
| `rotor_strike`, `rotor_tail_strike` | Collision | The swept discs of the rotors, as flat boxes. See [Blades](#blades) |
| `camera` | The two models | `Crew.Camera.Bone`: the eye of the pilot |
| `seat_pilot`, `exit_door_front_right` | Drawn | `Bone` and `Exit` of the seat |
| `board_door_front_right_interact` | Collision | The place where the pilot gets in |
| `door_front_left`, `door_front_right`, `door_left`, `door_right` | The two models | The doors |
| `cyclic_left_pitch`, `cyclic_left_roll`, and the same for `right` | Drawn | The control stick |

### Platform: `data/<pack>/platforms/<id>.json`

```json platforms
{
  "General": {"Name": "UH-60 Black Hawk", "Stack": 1, "Order": 46},
  "Model": {
    "File": "bedrock/uh60.json",
    "Texture": "textures/entity/uh60.png",
    "Bones": [
      {"Bone": "rotor", "Motion": "turn", "Axis": [0, 1, 0], "Drive": [{"Channel": "rotor_angle"}]},                // unit 1
      {"Bone": "rotor_tail", "Motion": "turn", "Axis": [0.928, 0.373, 0], "Drive": [{"Channel": "rotor_angle_1"}]} // unit 2
    ]
  },
  "Link": {"Guidance": "pilotable", "Autonomy": {"Hover": false, "ReturnHome": false}},
  "Drive": {
    "Type": "helicopter",
    "Control": {"AltitudeHold": false, "SelfLevel": true},
    "Gear": {
      "Wheels": [
        {"Bone": "wheel_left1", "Radius": 6.8, "Friction": 0.85,
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [0.0, 3.5], "Spring": 280000, "Damper": 36000, "MaxForce": 600000}},
        {"Bone": "wheel_right1", "Radius": 6.8, "Friction": 0.85,
         "Suspension": {"Style": "slider", "Axis": [0, 1, 0], "Travel": [0.0, 3.5], "Spring": 280000, "Damper": 36000, "MaxForce": 600000}},
        {"Bone": "wheel_tail", "Radius": 5.55, "Friction": 0.85,
         // The arm turns on "Pivot". A positive angle lifts the wheel: here the "Axis" is [-1, 0, 0].
         // The leg keeps "To" on the arm and points at "From" on the hull.
         "Suspension": {"Style": "arm", "Pivot": [1.35, 17, 143], "Axis": [-1, 0, 0], "Travel": [0, 14], "Spring": 70000,
                        "Damper": 10000, "Arm": "arm_tail",
                        "Strut": {"Bone": "strut_tail", "From": [1.35, 19.24, 153.4], "To": [1.35, 11.35, 150.9]}}}
      ]
    },
    "Propulsion": {
      "RotorTransmission": true,                    // one shaft connects the two rotors
      "AutoRotorBrake": true,                       // on the ground, a brake stops the rotor
      "Stores": [{"Id": "tank", "Resource": "fuel", "Fuel": "kerosene", "Volume": 900, "Initial": 450}], // litres
      "Units": [                                    // first the main rotor, then the tail rotor
        {"Engine": "breakline:uh60_main",
         "Drives": [{"Type": "propeller", "Bone": "rotor", "At": [0.1, 66.37, 7.5], "Axis": [0, 1, 0], "RotorDiameter": 13843, // mm
                     "Blades": 4, "Mass": 320, "Collective": {"Min": 0.65, "Max": 10.2}, "Cyclic": 14, "Spin": 1}]},
        {"Engine": {"Type": "turboshaft", "Drive": {"Power": 190, "Revs": {"Idle": 375, "Max": 1050}, "Store": "tank"},
                    "Timing": {"SpoolUp": 1.0, "SpoolDown": 2.8}},
         "Drives": [{"Type": "propeller", "Bone": "rotor_tail", "At": [-6.66, 75.5, 207.1], "Axis": [1, 0, 0], "RotorDiameter": 3352.8,
                     "Blades": 4, "Mass": 65, "Collective": {"Min": -13, "Max": 13}}]}
      ]
    }
  },
  "Body": {
    "Physics": {"DragCoefficient": 0.82},
    "Collision": {
      "Model": "bedrock/collision/uh60.json",
      "CenterOfMass": [0.1, 30, 7.5],
      "Groups": [
        {"Id": "collision", "Bones": ["collision"], "Mass": 6000},
        {"Id": "engine_left", "Bones": ["engine_left"], "Mass": 325},
        {"Id": "engine_right", "Bones": ["engine_right"], "Mass": 325},
        {"Id": "rotor", "Bones": ["rotor"], "Keyed": true, "Health": 300, "Damage": 0.15},  // the hub and the blades
        {"Id": "cabin", "Bones": ["cabin"], "Cover": true}, // no rain falls below this group; no particle shows in it
        {"Id": "wheel_left1", "Bones": ["wheel_left1"], "Mass": 35},
        {"Id": "wheel_right1", "Bones": ["wheel_right1"], "Mass": 35},
        {"Id": "wheel_tail", "Bones": ["wheel_tail"], "Mass": 30}
      ]
    },
    "Hull": {"Health": 400}
  },
  "Crew": {
    "Session": {"RequiresPower": false},            // the helicopter has no battery. Without this key, no player can enter it
    "Camera": {"Views": ["first", "chase"], "Bone": "camera", "FreeLook": true,
               "Chase": {"Distance": 20, "Pitch": 13, "Up": 1.2, "FollowPitch": false}, "Interface": "breakline:uh60"},
    "Seats": [
      {"Id": "pilot", "Bone": "seat_pilot", "Exit": "exit_door_front_right", "Interact": "board_door_front_right",
       "Eye": "cockpit",                            // the camera is at the head of the pilot: worn night vision works
       "Group": "cabin", "Enclosed": true, "Drive": true}
    ]
  },
  "Weapons": {"Attack": ["mcs:attack_wrench"]},     // a player picks the helicopter up only with a wrench
  "Use": {
    "InteractZones": [
      {"Id": "board_door_front_right", "Trigger": "hover", "Rows": []}, // the row to get in comes from Interact of the seat
      {"Id": "service", "Bone": "engine_left", "Trigger": "hover", "Rows": ["mcs:fuel", "mcs:pickup_wrench"]}
    ]
  }
}
```

The blocks `Stick`, `Lever` and `Helicopter` of `Drive.Control` set [how the helicopter flies](#how-it-flies). Copy all of them from the bundled UH-60.
The bundled UH-60 also has doors, more seats, screens in the cockpit, lamps and the cue set `breakline:rotor_wash`.

### How it flies

Copy `Drive.Control` of the bundled UH-60, then change these keys of the block `Helicopter` first:

| Key | UH-60 | What it changes |
|---|---|---|
| `MaxSpeed`, `MaxSpeedSpan` | 40, 15 | The highest speed, and how early the air starts to hold the craft |
| `MaxPitch`, `MaxBank` | 28, 30 | The largest tilt that the player can order |
| `CruisePitch` | absent | The nose-down tilt near `MaxSpeed`. A small value keeps the hull almost level in fast flight, but then the craft climbs at a high lever and a full push does not stop the climb |
| `HoverAssist` | 0.6 | How strongly the craft stops by itself without the stick. 0 is only for a trained pilot |
| `PowerOffControl` | 0.2 | How much of the stick and the pedals works in the air with the engines off. 1 is full control while the rotor turns |
| `PowerOffFade` | 0.8 | The time in seconds in which the controls become weak after the engines stop |
| `StickAttitudeGain` | 2 | Above 0, the position of the stick is the tilt. At 0 it is the rate of the tilt |
| `MaxYawRate` | 38 | How fast the pedals turn the craft |

The lever has its place for the hover in `Lever.Hover` (0.49 for the UH-60). If the craft climbs there, the engine or the
`Collective` of the main rotor is too strong for the mass.

`"GroundEffect": 1` on the main rotor gives more lift near the ground.

### Two engines

The two engines turn one shaft, so they are one unit. `Module` gives the first engine its health. `Twins` names the group of the second one:

```json platforms
{
  "From": "breakline:uh60",
  "Drive": {"Propulsion": {"Units": [
    {"Engine": "breakline:uh60_main",
     "Module": {"Group": "engine_right", "Health": 250, "Twins": ["engine_left"]},
     "Drives": [{"Type": "propeller", "Bone": "rotor", "At": [0.1, 66.37, 7.5], "Axis": [0, 1, 0], "RotorDiameter": 13843,
                 "Blades": 4, "Mass": 320, "Collective": {"Min": 0.65, "Max": 10.2}, "Cyclic": 14, "GroundEffect": 1, "Spin": 1}]},
    {"Engine": {"Type": "turboshaft", "Drive": {"Power": 190, "Revs": {"Idle": 375, "Max": 1050}, "Store": "tank"}},
     "Drives": [{"Type": "propeller", "Bone": "rotor_tail", "At": [-6.66, 75.5, 207.1], "Axis": [1, 0, 0], "RotorDiameter": 3352.8,
                 "Blades": 4, "Mass": 65, "Collective": {"Min": -13, "Max": 13}}]}
  ]}}
}
```

- Each engine gives an equal part of the power. With one engine out, a light helicopter still flies.
- With the two engines out, the rotor turns in the air that goes up through it. Lower the lever, then pull it near the ground.
- `engine_<n>_hp` (0 to 1) is the health of engine `n`: `engine_1_hp`, `engine_2_hp`. Use it for smoke, warnings and screens.
  The count starts at 1 and goes through `Units` in their order. In one unit, the engine of `Group` is before its `Twins`.

### Two main rotors

A helicopter can have a second main rotor in place of the tail rotor: coaxial (Ka-52), tandem (CH-47), or side by side. There is no key
for the layout. Write the two rotors at their places in `At`, and the game finds how each of them must move:

```json platforms
{
  "From": "breakline:uh60",
  "Drive": {"Propulsion": {"RotorTransmission": true, "Units": [
    {"Engine": "breakline:uh60_main",
     "Module": {"Group": "engine_right", "Health": 250, "Twins": ["engine_left"]},
     "Drives": [{"Type": "propeller", "Bone": "rotor", "At": [0, 66, 7.5], "Axis": [0, 1, 0], "RotorDiameter": 13843, "Blades": 3,
                 "Mass": 320, "Collective": {"Min": 0.65, "Max": 11.4}, "Cyclic": 14, "GroundEffect": 1,
                 "Spin": 1}]},                      // this rotor turns one way
    {"Engine": "breakline:uh60_main",               // the second unit gets its power from the first one: only its revs count
     "Drives": [{"Type": "propeller", "Bone": "rotor_tail", "At": [0, 84, 7.5], "Axis": [0, 1, 0], "RotorDiameter": 13843, "Blades": 3,
                 "Mass": 320, "Collective": {"Min": 0.65, "Max": 11.4}, "Cyclic": 14, "GroundEffect": 1,
                 "Spin": -1}]}                      // and this one the other way
  ]}}
}
```

| Layout | `At` of the rotors, pixels |
|---|---|
| Coaxial | One above the other: `[0, 66, 7.5]` and `[0, 84, 7.5]` |
| Tandem | At the front and at the rear: `[0, 66, -92]` and `[0, 76, 107]` |
| Side by side | On the two sides: `[-120, 66, 7.5]` and `[120, 66, 7.5]` |

- The second rotor is a main rotor if it has `Cyclic` and its `Axis` points up. Give the two rotors the same `Collective`.
- `Spin` must be 1 for one rotor and -1 for the other. The game stops with an error if they are the same.
- Put the centre of mass (`Body.Collision.CenterOfMass`) between the two rotors.
- The two rotors are on one shaft. If one of them breaks or a block stops it, the other one stops too.
- `RotorDifference` of the block `Helicopter` (0.5) is how far the blade angles of the two rotors can go apart. A greater value turns the
  nose of a coaxial helicopter faster.
- The second rotor has the variable `rotor_angle_1`. Write `"RotationGain": -1` in its row of `Model.Bones`, so that it turns the other way.
- [Blades](#blades), [a crash](#a-crash) and `PowerOffControl` work for the two rotors.

### A craft that falls

`"OnDestroyed": "fall"` on a seat keeps the player in a craft with no health while it falls. The player can leave it. On the ground the player is thrown out.
`EjectDamage` and `ImpactSpeed` of the seat set the damage. A seat near the place of the crash gets more of it.

### A crash

Without `Crash`, one contact takes 100 health at most, so a large hull survives each fall. With it, the speed decides:

```json platforms
{
  "From": "breakline:uh60",
  "Body": {"Hull": {"Health": 700, "Crash": {
    "SafeSpeed": 4,                                 // no damage up to here, blocks per second
    "LossSpeed": 14,                               // the hull is lost from here
    "SideShare": 0.5,                               // the nose, the sides and the roof bear half of these speeds
    "Blast": "fpvdrones:rpo_a",                     // a round: its warhead goes off when the hull breaks
    "BlastFuel": 0.2,                               // with less fuel than this share there is no blast
    "Parts": [
      {"Group": "rotor_tail", "Bones": ["boom", "fin"], "Speed": 7}
    ]
  }}}
}
```

- A part of `Parts` is lost when one of its `Bones` hits something at its `Speed`. With no `Bones`, each contact counts.
- The contacts of one crash cost together what the hardest of them costs.
- `NoHealthBlast` sets how hard a craft with no health must come down for the blast. `BlastCrewDamage` is the damage of the blast to the crew.
- `NearJolt` and `FarJolt` multiply the damage of the crash for a seat near the contact and for a seat far from it.
- The block works for each craft, and not only for a helicopter. Against a different craft, the masses share the speed.
- A pilot can save a helicopter with dead engines: the lever down, then up near the ground. The UH-60 needs this about 8 blocks up.

### Blades

Put one box for each blade on the collision bone `rotor`, at its rest place. The group of the bone has `"Keyed": true`,
and `Drive.Propulsion` has `"RotorTransmission": true`. Then the boxes turn with the drawn rotor and are solid:

- A player and a round hit them.
- A block stops them. The shaft stands until the block is gone, also while the engine runs.
- A fast rotor that a block stops gets damage and throws the helicopter.

The boxes of a bone `<name>_strike` are the swept disc. They are not solid. A player or a mob that touches a turning disc dies.
The crew in the seats is safe. For a rotor without solid blades, for example the tail rotor, a block in the disc damages the part.

The part needs a group with `Health`. A main rotor with no health stops, and the helicopter falls.

`Drive.Propellers.PropStrike` has the numbers:

| Key | Default | What it changes |
|---|---|---|
| `CutsFrom` | 0.2 | The share of the full speed above which the blades kill and get damage |
| `StopDamage` | 0.5 | The share of the health that one stop at full speed takes. 1 breaks the rotor at once |
| `StopPush` | 0.35 | How strongly a stop throws the helicopter. 0 is no throw |
| `HitsToBreak` | 8 | The ticks in a different craft that destroy the blades. For a disc without solid blades, also the ticks in a block |
| `CraftDamage` | 1 | Multiplies the damage of the blades to the different craft |
| `FullMass` | 200 | In kilograms: a lighter craft damages the blades less |

### Screens

A screen is a face of a bone in the cockpit. A screen with one page needs no keys and no mechanisms:

```json platforms
{
  "From": "breakline:uh60",
  "Crew": {"Screens": [
    {"Bone": "cockpit_mfd_1", "Source": "page", "Face": "south", "Resolution": [338, 248], "Pages": ["eicas"]}
  ]}
}
```

- `pfd`, `eicas`, `nav` and `map` are the pages of the Breakline pack. A craft of a different pack writes `breakline:pfd`.
- For your page, write its id: `engine` is the document `data/<pack>/pages/engine.json`. See
  [A page of a screen](#a-page-of-a-screen).

For more pages, add a row in `Keys` for each page. The keys make their mechanisms, their travel and their click. See
[A display in the cockpit](#a-display-in-the-cockpit). The full display of the UH-60 is one part:
`{"Bone": "cockpit_mfd_1", "From": "breakline:mfd"}`.

### Sound and dust

- The engine document has the sound. `Loudness` sets how far players hear it: 155 is 294 blocks, 175 is 512 and 190 is 776.
  A louder source is also louder near the craft, so make `Volume` lower.
- The recordings have the blades in them. When a block stops the rotor, or the rotor breaks, all sounds die away in `StallFade`
  seconds (the default is 1). Under the share `QuietBelow` of the full speed (0.3), the sound gets quiet.
- For the dust, add `{"Set": {"From": "breakline:rotor_wash"}}` to `Effects.Cues`. It starts at 65 turns a minute of the rotor.
  For a rotor with a different speed, copy the set and change `"rpm": {"Min": 65}` to a third of its full speed.

### The helicopter in the wind

The helicopter needs no key for the wind. Its large mass makes the shake small, but a side wind moves it.
How to test it: [Craft in the wind](#craft-in-the-wind).

### Main engine: `data/<pack>/engines/<id>.json`

Copy from: `data/breakline/engines/uh60_main.json` in the jar of `breakline`.

## Hand weapon

Copy from: `data/mcsp/platforms/m4.json` in the jar of `mcsp` (a rifle with parts and clips).
It starts with `"From": "mcsp:rifle_hand"`. This parent has the poses, the sway, the arms and the model for other players.
It also has the place to pick the weapon up, and `FireControl` for the mount `rifle`.
The file of the parent: `data/mcsp/platforms/rifle_hand.json` in the jar of `mcsp`.
Steps, files and checks: [README](#how-to-make-a-craft-a-weapon-or-a-mine).

### Bones

| Bone | Model | Use |
|---|---|---|
| `fire` | Drawn | `Attach.Bone` and `FirePosition` of the mount point: the muzzle |
| `leftarm`, `rightarm` | Drawn | The hands. The parent names them |
| `barrel` | Drawn | The part that glows when it is hot |
| `eject` | Drawn | The point where the case goes out |
| `magazine`, `sight_iron_rear_leaf`, `sight_iron_front_leaf` | Drawn | The groups: the parts that move in the item viewer |
| `_cb_optic` | Drawn | `At` of the slot for the sight |
| `sight_iron_aim` | Drawn | The aim of the parent. The M4 does not have this bone: it aims only through a sight |
| `collision` | Collision | The place to pick the weapon up. The parent names it |

If your model has iron sights, add the bone `sight_iron_aim` and delete the block `Aim` of the example.
The marks of a sight are for still air. A [wind](#rounds-in-the-wind) moves the round, and the shooter corrects the aim.

### Platform: `data/<pack>/platforms/<id>.json`

```json platforms
{
  "From": "mcsp:rifle_hand",
  "General": {"Name": {"en": "M4 Carbine", "ru": "Карабин M4"}, "Stack": 1, "Order": 67},
  "Model": {
    "File": "bedrock/m4.json",
    "Clips": "mcsp:animations/m4a1.animation.json", // the file of each clip "#name"
    "Texture": "textures/m4.png"
  },
  "Body": {
    "Collision": {
      "Model": "bedrock/collision/m4.json",
      "Groups": [                                   // the mass of the weapon is the sum of these masses, in kg
        {"Id": "magazine", "Bones": ["magazine"], "Mass": 0.49, "Material": "metal"},
        {"Id": "sight_iron_rear_leaf", "Bones": ["sight_iron_rear_leaf"], "Mass": 0.051, "Material": "metal"},
        {"Id": "sight_iron_front_leaf", "Bones": ["sight_iron_front_leaf"], "Mass": 0.043, "Material": "metal"},
        {"Id": "rest", "Bones": [], "Mass": 2.316}
      ]
    }
  },
  "Crew": {
    "Hand": {
      "Aim": {"Bone": ""},                          // no iron sights
      "Parts": [{
        "Id": "optic",
        "Label": {"en": "Optic", "ru": "Оптика"},
        "At": "_cb_optic",
        "Default": "scope",
        "Options": [{"Id": "scope", "From": "mcsp:rifle_scope", // presets/parts/<id>.json
                     "Model": {"File": "bedrock/parts/m4/optic_scope.json"}}] // a file in the pack of the weapon
      }]
    }
  },
  "Weapons": {
    "Mounts": [{
      "Id": "rifle",                                // FireControl of the parent names this id
      "Projectile": "mcsp:556_m855",
      "Points": [{"Id": "rifle", "Attach": {"Bone": "fire"}, "FirePosition": "fire",
                  "Magazine": {"Capacity": 30, "Reload": {"Duration": 1.95, "EmptyDuration": 2.17, "Infinite": true}}}], // seconds
      "Release": "operator",                        // the round starts at the muzzle that the player sees
      "When": {"sprint": {"Max": 0.25}},            // no fire during a sprint
      "Launch": {"Energy": 320.0, "Recoil": 6.0},   // joules, newton seconds
      "RateOfFire": 650,                            // rounds per minute
      "Cues": [{"On": "fire", "From": "mcsp:m4a1_fire", "Shake": ["mcsp:rifle_shot", "mcs:muzzle_blast"]},
               {"On": "fire", "From": "mcsp:rifle_flash"},
               {"On": "fire", "From": "mcsp:case_556"}]
    }]
  }
}
```

The bundled M4 has more parts: a selector, a grip, a flashlight, a side sight, the heat of the barrel, and the clips.
The clips are in `Crew.Hand.Cues`. The parts that move in the item viewer are in `Crew.View.Play`.
If an option names an `Item` of your pack and there is no file for the item, the game makes the item.
For a weapon that fires a rocket, read [A launcher](#a-launcher).

## Mine or charge

Copy from these files of the pack FPV Drones:

- Anti-tank: `data/fpvdrones/objects/tm62.json` in the jar of `fpvdrones` and `data/fpvdrones/projectiles/tm62.json` in the jar of `fpvdrones`.
- Anti-personnel: `data/fpvdrones/objects/petal_mine.json` in the jar of `fpvdrones` and `data/fpvdrones/projectiles/petal_mine.json` in the jar of `fpvdrones`.

How the parts work: [Mines and charges](#mines-and-charges). Load errors and checks: [README](#check).

### A mine is two documents

| File | Content |
|---|---|
| `data/<pack>/projectiles/<id>.json` | The round: the explosion and the item. `World.Object` names the object |
| `data/<pack>/objects/<id>.json` | The mine on the ground. Its function `charge` names the round in `Round` |

The item of the round puts the object on the ground. So one item goes in a hand, on a drone and in the ground. Use the
same id for the two files.

### Bones

| Bone | Model | Use |
|---|---|---|
| `<name>`, for example `tm62` | Drawn and collision | The body of the mine, its group and its zone |
| `<name>_interact` | Collision | The box that the player points at |
| `fuze` | Drawn | The detonator, `Fuze.Bone`. It is hidden while it is out |

A second mine lies on the collision boxes of the first one. Keep the cap of the detonator out of these boxes.
A box that is thinner than 2 pixels counts as 2 pixels.

### The smallest anti-tank mine

These two documents use the model and the texture of the bundled TM-62. Replace them with your files.

```json projectiles
// data/demo/projectiles/at_mine.json
{
  "General": {"Name": "Training Mine", "Stack": 16, "Order": 100},
  "Model": {"File": "fpvdrones:bedrock/tm62.json", "Texture": "fpvdrones:textures/entity/tm62.png"},
  "World": {"Object": "at_mine"},
  "Body": {"Mass": 9.5},                       // kg
  "Rules": {
    "ArmorClass": "mcs:mbt",                   // without this key, ContactDamage does nothing to armour
    "Warhead": {
      "Blast": {"Power": 8, "BlastRadius": 16, "KillZone": 4, "BlastDamage": 80, "ChargeMass": 7.5, "ArmorClass": "mcs:ifv"},
      "ContactDamage": 2400                    // damage to the part that is on the mine
    },
    "Stats": {"BlastRadius": 16, "BlastDamage": 80, "KillZone": 4, "BlockPower": 0.15} // a hole of 3 x 3 blocks, 1 deep
  }
}
```

```json objects
// data/demo/objects/at_mine.json
{
  "General": {"Name": "Training Mine"},
  "Model": {"File": "fpvdrones:bedrock/tm62.json", "Texture": "fpvdrones:textures/entity/tm62.png"},
  "Body": {
    "Collision": {"Groups": [{"Id": "tm62", "Bones": ["tm62"], "Mass": 9.5}]}, // kg
    "Hull": {"Health": 200},                   // at 0 the mine explodes
    "Bury": {"Bones": ["fuze"]}                // the detonator stays above the ground
  },
  "Use": {
    "InteractZones": [{"Id": "tm62", "Rows": ["mcs:charge_service"]}],
    "Functions": [
      {
        "Type": "charge",
        "Round": "at_mine",
        "Fuze": {"Bone": "fuze"},              // a part that the player sets
        "When": {"load": {"Min": 150}}         // kg: a wheel or a track, not a person
      }
    ]
  }
}
```

Test it:

1. Hold the item and right-click the top face of a block.
2. Look at the mine. Hold the interact key on "Set detonator".
3. Hold the interact key on "Bury". The block must be one of `Bury.Blocks`.
4. Wait 3 seconds, the default of `ArmingDelay`. Then drive a vehicle over the mine.

### Complete the mine

Replace your object file with this copy of the bundled TM-62 object. The bundled object has more keys.
A list replaces the list of the parent, so write each list that you change in full:

```json objects
// data/demo/objects/at_mine.json
{
  "From": "fpvdrones:tm62",
  "General": {"Name": "Training Mine", "Short": "Training Mine"},
  "Use": {
    "Rules": [
      {"Item": {"Item": "demo:at_mine"}, "Does": [{"Effect": "stack"}]}, // a second mine goes on this one
      "mcs:use_object"
    ],
    "Functions": [
      {
        "Type": "charge",
        "Round": "at_mine",
        "Fuze": {"Bone": "fuze"},
        "ArmingDelay": 5,                             // seconds
        "When": {"load": {"Min": 150}},
        "TriggerDelay": 0.25,                         // seconds from the trigger to the explosion
        "SelfDestruct": {"After": 86400, "Share": 0.5}, // seconds, then a 50 % chance to explode
        "Cord": {"Reach": 15}                         // blocks
      }
    ]
  }
}
```

| From the parent | What the player gets |
|---|---|
| `Model.Visibility` | He sees a buried mine only when he is near and looks at its place. A mine on the ground is always in view: [Visibility](#visibility) |
| `Link.Metal` | A [mine detector](#mine-detector) feels the mine |
| `Body.Bury.Soil` | A spot of fresh soil around a buried mine |
| The preset `mcs:charge_cord` in the zone | "Tie with cord" and "Cut the cord". The function needs `Cord` for them |
| `Effects.Cues` with `"On": "mark"` | Sounds when he puts the mine down, sets the detonator, digs and brushes, and the click before the explosion |

How the stack works: [A mine on a mine](#a-mine-on-a-mine).
The timer, radio and smart kinds below copy the TM-62 object too.
Each of them takes a TM-62 on its top until you write its `Use.Rules`.

### Other kinds

Each kind is the same function with a different `When`: [What sets off a charge](#what-sets-off-a-charge).

| Kind | `When` reads | It also needs |
|---|---|---|
| [Anti-personnel with a trap](#anti-personnel-with-a-trap) | `load`, `lifted` | - |
| [Timer](#timer) | `armed_time` | A variable and two menu rows |
| [Radio](#radio) | `signal` | A receiver |
| [Smart](#smart) | `near`, `target_mass`, `hostile`, `passed` | `Sense` |
| [Jumping](#jumping) | `load` | A round that throws out a second round |

#### Anti-personnel with a trap

```json projectiles
// data/demo/projectiles/trap_mine.json
{
  "From": "fpvdrones:petal_mine",
  "General": {"Name": "Trap Mine", "Short": "Trap Mine", "Usage": null},
  "World": {"Object": "trap_mine"}
}
```

```json objects
// data/demo/objects/trap_mine.json
{
  "From": "fpvdrones:petal_mine",
  "General": {"Name": "Trap Mine", "Short": "Trap Mine"},
  "Use": {
    "Functions": [
      {"Type": "charge", "Round": "trap_mine", "ArmingDelay": 10,
       "When": {"Any": [{"load": {"Min": 15}}, {"lifted": true}]}}
    ]
  }
}
```

`lifted` is true while a player picks up the mine. An armed mine with this row explodes in his hands.
Without the row, he gets the mine back.

#### Timer

The round is a copy of the TM-62 round with its own object:

```json projectiles
// data/demo/projectiles/timer_mine.json
{
  "From": "fpvdrones:tm62",
  "General": {"Name": "Timer Charge", "Short": "Timer Charge", "Usage": null},
  "World": {"Object": "timer_mine"}
}
```

```json objects
// data/demo/objects/timer_mine.json
{
  "From": "fpvdrones:tm62",
  "General": {"Name": "Timer Charge", "Short": "Timer Charge"},
  "Use": {
    "InteractZones": {
      "tm62": {"Rows": ["...",                        // keep the rows of the parent
        {"Label": "message.demo.timer_long", "When": {"delay": "short"}, "Value": "delay", "Does": [{"Set": {"delay": "long"}}]},
        {"Label": "message.demo.timer_short", "When": {"delay": "long"}, "Value": "delay", "Does": [{"Set": {"delay": "short"}}]}
      ]}
    },
    "Functions": [
      {"Type": "charge", "Round": "timer_mine", "Fuze": {"Bone": "fuze"}, "ArmingDelay": 5, "Cord": {"Reach": 15},
       "When": {"Any": [
         {"delay": "short", "armed_time": {"Min": 30}},   // seconds
         {"delay": "long", "armed_time": {"Min": 300}}
       ]}}
    ]
  },
  "Effects": {"Variables": {"delay": {"ValueKind": "state", "Values": ["short", "long"]}}}
}
```

Write the texts of the two rows in `assets/demo/lang/en_us.json`: `message.demo.timer_long` and `message.demo.timer_short`.
`armed_time` starts when the charge is armed. For one fixed time, write `"When": {"armed_time": {"Min": 30}}` and no variable.

#### Radio

Make the round as for the timer, with the id `radio_charge`.

```json objects
// data/demo/objects/radio_charge.json
{
  "From": "fpvdrones:tm62",
  "General": {"Name": "Radio Charge", "Short": "Radio Charge"},
  "Crew": {"Devices": [{"Device": "fpvdrones:receiver"}]},
  "Use": {
    "Functions": [
      {"Type": "charge", "Round": "radio_charge", "Fuze": {"Bone": "fuze"}, "Cord": {"Reach": 15},
       "When": {"signal": true}}
    ]
  }
}
```

1. Put the charge down and set the detonator.
2. Right-click the charge with the remote of the FPV drone.
3. Go away and right-click with the remote.

Pairing, range and jammers: [Radio charge](#radio-charge).

#### Smart

Make the round as for the timer, with the id `smart_mine`.

```json objects
// data/demo/objects/smart_mine.json
{
  "From": "fpvdrones:tm62",
  "General": {"Name": "Smart Mine", "Short": "Smart Mine"},
  "Use": {
    "Functions": [
      {"Type": "charge", "Round": "smart_mine", "Fuze": {"Bone": "fuze"}, "Cord": {"Reach": 15},
       "Sense": {"Reach": 3, "Targets": ["craft"]},   // blocks
       "When": {"near": {"Max": 2}, "target_mass": {"Min": 8000}, "hostile": true, "passed": {"Min": 2}}}
    ]
  }
}
```

It explodes near a hostile vehicle of 8000 kg or more, after two other vehicles went past. `hostile` needs two sides:
[What sets off a charge](#what-sets-off-a-charge).

#### Jumping

The first round only throws. It has no blast and no fragments. The second round explodes in the air.

```json projectiles
// data/demo/projectiles/jump_mine.json
{
  "From": "fpvdrones:petal_mine",
  "General": {"Name": "Jumping Mine", "Short": "Jumping Mine", "Usage": null},
  "World": {"Object": "jump_mine"},
  "Rules": {
    "Warhead": {
      "Blast": null,
      "Fragmentation": null,
      "Cluster": {
        "Round": "jump_charge",
        "Speed": 8,                              // blocks per second
        "Direction": "up",
        "HalfAngle": 0,                          // straight up
        "Fuse": 0.15                             // seconds: about 1 block high (estimate)
      }
    }
  }
}
```

```json projectiles
// data/demo/projectiles/jump_charge.json
{
  "From": "fpvdrones:petal_mine",
  "General": {"Name": "Jumping Charge", "Stack": null},  // no item
  "World": {"Object": null},
  "Rules": {
    "Warhead": {
      "Blast": {"Power": 3, "BlastRadius": 6, "KillZone": 1.5, "BlastDamage": 30, "ChargeMass": 0.2},
      "Fragmentation": {"Count": 512, "Reach": 16, "Mass": 0.001, "Speed": 900}
    },
    "Stats": {"LethalRange": 2, "BaseDamage": 4, "ScaleDamage": 1.3, "DamageCap": 45, "BlastRadius": 6, "BlastDamage": 30, "KillZone": 1.5}
  }
}
```

```json objects
// data/demo/objects/jump_mine.json
{
  "From": "fpvdrones:petal_mine",
  "General": {"Name": "Jumping Mine", "Short": "Jumping Mine"},
  "Use": {
    "Functions": [
      {"Type": "charge", "Round": "jump_mine", "ArmingDelay": 5, "When": {"load": {"Min": 15}}}
    ]
  }
}
```

### A round that leaves mines

This rocket puts 24 petal mines on the ground where it explodes. Their detonators are in.

```json projectiles
// data/demo/projectiles/mine_rocket.json
{
  "From": "fpvdrones:70mm_rocket",
  "General": {"Name": "70mm Mine Rocket", "Short": "Mine Rocket", "Usage": null},
  "Rules": {
    "Warhead": {
      "Blast": null,
      "Fragmentation": null,
      "ArmorPiercing": null,
      "ContactDamage": null,
      "Cluster": {
        "Object": "fpvdrones:petal_mine",
        "Count": 24,
        "Speed": 12,                             // blocks per second
        "Direction": "up",
        "HalfAngle": 70,                         // degrees
        "SpeedShare": 0.1                        // the mines keep 10 % of the speed of the rocket
      }
    }
  }
}
```

A player fires it as each other round. Write its id in `Projectile` of a mount: [Weapons on a craft](#weapons-on-a-craft).

### A line charge

This rocket puts 24 small charges on the ground, back along its way. After 1 second they explode.
A mine that is near them explodes too: [Charges that explode together](#charges-that-explode-together).

```json projectiles
// data/demo/projectiles/line_rocket.json
{
  "From": "fpvdrones:70mm_rocket",
  "General": {"Name": "70mm Line Charge", "Short": "Line Charge", "Usage": null},
  "Rules": {
    "Warhead": {
      "Blast": null,
      "Fragmentation": null,
      "ArmorPiercing": null,
      "ContactDamage": null,
      "Cluster": {
        "Round": "line_block",
        "Count": 24,
        "Line": {"Length": 24},                  // blocks
        "Fuse": 1                                // seconds
      }
    }
  }
}
```

```json projectiles
// data/demo/projectiles/line_block.json
{
  "From": "fpvdrones:petal_mine",
  "General": {"Name": "Line Charge Block", "Stack": null},
  "World": {"Object": null},
  "Rules": {
    "Warhead": {
      "Fragmentation": null,
      "Blast": {"Power": 4, "BlastRadius": 4, "KillZone": 2, "BlastDamage": 40, "ChargeMass": 1}
    }
  }
}
```

## Names in a pack

Use these names in a model and in its JSON. `PackNamingTest` reads the tables and checks each bundled pack.

### Rules

1. Find the part in the tables. Use its name.
2. The part is not there: open a craft of the same kind and use its name for that part.
3. No craft has the part: make a name by the form below. Add it to a table here in the same commit.
4. Do not give a second name to a part that has one. Do not rename a part of a present craft.
5. A bone, its collision bone and its `Body.Collision.Groups[].Id` have the same name.
6. The bones of a model from the owner stay as they are. If a name differs, write it under "Old names".

An add-on can depend on each name here, except the names under "Parts of one craft" and "Old names".

**The form**: `<part>[_<place>][_<side>][<n>]`, small letters, words joined with `_`, no spaces: `wheel_left1`, `turret_box_left`.

- The front of a craft is -Z in the model file.
- `<side>` is `left` for -X in the model file and `right` for +X. **This is not the side of the driver.**
  A person who looks at the front of the craft sees `left` on the left. The driver of a left-hand-drive car sits on the `right`.
- Two groups of names use the side of the person: `wheel_grip_<side>` and the limbs of `seat_<seat>_left_arm` and similar bones.
- A text for the player (`Label`, `Name`) gives the side of the driver: the label of `door_left` is "Right door".
- `<end>` is `front` or `rear`. Use `back` only where a table has it. `<door>` is a side, `rear`, or an end and a side: `front_left`.
- `<n>` starts at 1 at the front. There is no `_` before it. A single part has no number.
- `<seat>`, `<mount>` and `<slot>` are ids from the tables below. `<option>` is the id of an option of the weapon.

### Files

| File | Name |
|---|---|
| Craft document | `data/<pack>/platforms/<id>.json` |
| Drawn model | `assets/<pack>/bedrock/<id>.json` |
| Collision model | `assets/<pack>/bedrock/collision/<id>.json` |
| Parts of a hand weapon | `assets/<pack>/bedrock/parts/<id>/<option>.json` |
| Texture of a craft | `assets/<pack>/textures/entity/<id>.png`, a paint: `<id>_<paint>.png`, a layer: `<id>_<layer>.png` |
| Model of a part that one craft changes | `assets/<pack>/bedrock/<id>_<part>.json` and `bedrock/collision/<id>_<part>.json`: `molniya1_battery` |
| Texture of such a part | `assets/<pack>/textures/entity/<id>_<part>.png`, a layer on it: `<id>_<part>_<layer>.png` |
| Texture of a hand weapon | `assets/<pack>/textures/<id>.png` |
| Clips | `assets/<pack>/animations/<id>.animation.json` |
| Sounds of a craft | `assets/<pack>/sounds/<id>/ext/<name>.ogg` (outside), `<id>/int/<name>.ogg` (in the cab) |
| Item model | `assets/<pack>/models/item/<item>.json` |
| Picture of the pack in the creative tab | `assets/<pack>/textures/gui/tab/<pack>.png` |
| Interface | `data/<pack>/interfaces/<id>.json` |
| Page of a screen | `data/<pack>/pages/<id>.json` |
| Class of a vehicle | `data/<pack>/presets/classes/<id>.json`. The game has `mcs:car`, `mcs:suv`, `mcs:truck`, `mcs:tank` |
| Projectile | `data/<pack>/projectiles/<calibre>_<name>.json`: `120mm_dm11` |
| Object | `data/<pack>/objects/<id>.json`. A mine and its round can have the same id: `tm62` |
| Cue | `data/<pack>/cues/<family>_<what>.json`: `track_dirt`, `damage_smoke`, `wreck_fire` |

`<id>` is the name of the craft in small letters: `leopard2a6`. Crafts that share a model name the file of the first one.

### Names the engine reads

Give these names to the bones. The Java code looks for them.

| Bone | Meaning |
|---|---|
| `collision` | The parent of all boxes in a collision model |
| `wheels` | In a collision model: this fixed-wing craft has wheels |
| `<name>_interact` | A box that the player can only point at. The zone is `<name>` |
| `<name>_strike` | In a collision model: where the spinning part on the bone `<name>` strikes. It is not solid |
| `camera` | The eye, when `Crew.Camera.Bone` is absent |
| `battery_mount` | The place of the battery. The installed battery is the bone `battery` |
| `rotor`, `engine`, `aileron_<side>_front`, `aileron_<side>_back` | They move without `Model.Bones` rows |
| `vintleftfront`, `vintrightfront`, `vintleftback`, `vintrightback` | The four propellers of a multirotor |
| `<bone>blur` | The blur disc of the propeller `<bone>` that has a row in `Drive.Propellers.Mounts` |
| `<bone>_blur` | The blur disc of a propeller that has a drive and no such row: `rotor_blur` |
| `<bone>_blur_tip` | A point of the same propeller. The game draws the disc out to it |
| `seat_<seat>_head`, `_body`, `_left_arm`, `_right_arm`, `_left_leg`, `_right_leg` | The drawn occupant of a seat |

### Craft bones and collision groups

| Name | Part |
|---|---|
| `hull` | The drawn hull. Its collision group is `collision` |
| `rest` | Only a group, with `"Bones": []`: the mass of all that has no group |
| `main` | The body of an aircraft |
| `turret`, `gun`, `barrel`, `cupola`, `turret_sight` | The main weapon |
| `turret_loader`, `turret_mg`, `barrel_<mount>`, `barrel_loader`, `rws_yaw`, `rws_pitch` | A second weapon |
| `barrel_<side>` | The barrels of a twin gun |
| `firepos`, `firepos_<mount>`, `firepos_loader`, `firepos_<side><n>` | The muzzle point of a gun |
| `<side>_rocket<n>`, `fire_pos_<side><n>` | A rocket in its tube, the point where it starts |
| `<side>_bomb<n>` | A bomb under a wing |
| `tow_fire<n>`, `tow_hatch` | The TOW launcher |
| `eject` | The point where cases leave |
| `turret_box`, `turret_box_<side>`, `turret_cage`, `turret_bustle` | Parts of the turret |
| `wheel_<side><n>` | A wheel |
| `sprocket_<side>`, `idler_<side>`, `return_roller_<side><n>`, `track_line_<side>` | A track |
| `wheel_<side>_<end><n>`, `sprocket_<side>_<end>`, `track_line_<side>_<end>` | The same parts of a craft with four tracks |
| `fender_<side>`, `skirt`, `skirt_<side>`, `mud_flap_<side>`, `armour_<side>` | Side plates |
| `door_<door>`, `hatch_<seat>`, `hatch_roof_<side>`, `hatch_engine` | A door, the hatch of a seat, a hatch in the roof, the hatch over the engine |
| `seat_<seat>`, `exit_<seat>` | The place of an occupant, the place where it leaves |
| `exit_<side>`, `exit_rear`, `exit_rear_<side>`, `exit_front_<side>` | An exit that seats share |
| `steering_wheel`, `wheel_grip_<side>` | The wheel and the places of the hands |
| `pedal_gas`, `pedal_brake`, `pedal_clutch`, `gear_lever`, `radio`, `ignition` | The cab |
| `engine`, `exhaust`, `exhaust_<side>` | The smoke and sound points |
| `lamp_<side>`, `stop_<side>`, `stop_middle`, `reverse_<side>`, `marker_<side>`, `indicator_<side>`, `lamp_top_<side>` | Lights |
| `tow_front`, `tow_rear`, `deck`, `cargo` | Places for a chain and for riders |
| `antenna_<n>`, `decor_<side><n>` | Small parts. Only `antenna_<n>` has a `_` before the number |
| `camera_<mount>`, `camera_<seat>`, `camera_pitch` | A second sight |
| `camera_pos` | The eye of a fixed-wing craft with a camera that turns |
| `rotor`, `rotor_tail`, `rotor_blur`, `rotorblur` | Propellers and their blur discs |
| `wing_<side>`, `tail_<side>`, `fin_<side>`, `stab`, `elevator`, `nose`, `tail` | Parts of an aircraft |
| `wing_<side>_upper`, `wing_<side>_lower`, `tail_<side>_upper`, `tail_<side>_lower` | Two pairs of wings |
| `wheel_front`, `wheel_<side>_back`, `wheel_tail` | The wheels of an aircraft |
| `arm_tail`, `strut_tail` | The drag arm and the shock absorber of a tail wheel |
| `payload_mount`, `pylon_<side>`, `pylon_<side><n>`, `warhead` | The load |
| `battery` | The group of the installed battery |
| `fuze` | The fuze of a round or the detonator of a mine, in the drawn model |
| `roller` | A mine roller in front of the wheels |

### Bones of a hand weapon

| Name | Part |
|---|---|
| `fire`, `barrel`, `magazine`, `bolt`, `bullet`, `charging_handle`, `selector`, `mag_release`, `stock`, `handguard`, `foregrip`, `pistol_grip`, `flashlight`, `flashlight_lens`, `laser`, `ubgl_fire` | The parts of the gun |
| `sight_iron_aim`, `sight_iron_front`, `sight_iron_rear`, `sight_iron_front_leaf`, `sight_iron_rear_leaf` | Iron sights |
| `lefthand_pos`, `righthand_pos`, `leftarm`, `rightarm`, `lefthand`, `righthand` | The hands |
| `mag_and_lefthand`, `mag_and_bullet`, `constraint`, `brake`, `aim` | Parents that only the clips move |
| `additional_magazine`, `bipod_<side>`, `optic_mount` | Extra parts |
| `wrench` | The tool of a hand platform `<tool>_hand` |
| `_cb_<slot>`, `_cb_<slot>_rail_front`, `_cb_<slot>_rail_rear` | The place of a slot and the ends of its rail |
| `<slot>_<option>` | The model of an option: `muzzle_suppressor`, `optic_romeo8t` |
| `<option bone>_fire`, `_aim`, `_ocular`, `_objective`, `_cap`, `_cap_front`, `_cap_rear` | The points of an option |

### Ids

| Kind | Ids |
|---|---|
| Seat | `commander`, `driver`, `gunner`, `loader`, `pilot`, `copilot`, `front_<side>`, `rear_<side>`, `rear_middle`, `third_<side>`, `troop<n>`, `crew<n>`, `rider_<side>`, `gunner_<side>`, `gunner_rws`. `operator` is a remote seat |
| Mount | `cannon`, `autocannon`, `grenade_launcher`, `coax`, `mg`, `loader_mg`, `rws`, `tow`, `atgm`, `aa`, `hellfire`, `payload`. In the hand: `rifle`, `ubgl`, `mag`, and `rifle_<option>` for a magazine with a different round |
| Zone | `rear`, `tow_front`, `tow_rear`, `deck`, `hatch`, `service`, `body`, `radio`, `ignition`, `gear_lever`, `trunk`, `troop`, `door_<door>`, `hatch_<seat>`, `hatch_roof_<side>`, `hatch_engine`, `seat_<seat>`. For a repair: `wheel`, `track`, `turret_repair`, `gun_repair`, `rws_repair`, `door_repair`. In the hand: `gun`, `magazine`, `round` |
| Action | `lights`, `diff`, `launcher`, `cab_view`, `chute`, `mast`, `ride`, `jammer`, `door_<door>`, `hatch_<seat>`, `hatch_roof_<side>` |
| Mechanism | `wreck`, `diff`, `radio`, `launcher`, `ride`, `mast`, `chute`, `trunk`, `door_<door>`, `hatch_<seat>`, `hatch_roof_<side>`, `hatch_engine` |
| Gear drive | `left`, `right` for tracks. `fl`, `fr`, `ml`, `mr`, `rl`, `rr` for wheels. `a<n>l`, `a<n>r` for four axles |
| Store | `tank`, `pack` |
| Hand slot | `optic`, `muzzle`, `grip`, `stock`, `magazine`, `handguard`, `barrel`, `laser`, `side_sight`, `flashlight`, `selector`, `ubgl`, `foregrip`, `mode`, `fold`, `box` |

The game adds the action `horn` to a vehicle with a horn. Your own action with this id replaces it: [The horn](#the-horn).
An action, its mechanism and its bone have the same id: `door_front_left`. The id of a mount point is the id of its mount.
The load of a craft is different: its point has the id `payload_mount`, and a craft has only one. Only this point can hold a round on a joint.
Its round explodes when the craft strikes a target.

### Mines and charges

| Name | Meaning |
|---|---|
| `<id>` | A mine: its body bone, its collision group and its zone: `tm62`, `petal_mine` |
| `fuze` | The detonator, the bone of `Fuze.Bone` |
| `place` | The mark of an object that a player puts down |
| `fuze`, `dig`, `brush` | The marks of the detonator rows, of "Bury" and of "Clean off the soil" |
| `trigger` | The mark of a charge that waits for its `TriggerDelay` |
| `repair` | The mark of a repair with a wrench (`mcs:repair`) |
| `repair_<part>` | A row preset with the time and the sounds of the repair of a part: `repair_wheel`, `repair_track`, `repair_object` |
| `repair_<part>_work`, `repair_<part>_done` | The cues of a repair: during the work and at its end. `repair_start` and `repair_stop` are for all parts |
| `<tool>_hand` | A hand platform that shows a tool during an action (`Hand` of a row): `wrench_hand`. The bone of the tool has the name of the tool: `wrench` |
| `jammer` | The switch of a jammer: the variable and the action |
| `detector` | The variable of a mine detector |

### Parts of one craft

These names are correct. Use them if your craft has the same part.

| Kind | Names |
|---|---|
| Bone | `anti_collision_light`, `upper_anti_collision_light`, `position_light_<side>`, `apron_<side>`, `arat_<side>`, `boom_<side>`, `cab_lamp`, `cabin`, `cage`, `camera_ols`, `ols`, `radar`, `chain_front_<side>`, `citv`, `cockpit_mfd_<n>`, `cockpit_mfd_<n>_bezel`, `cockpit_mfd_<n>_key_pfd`, `cockpit_mfd_<n>_key_eicas`, `cockpit_mfd_<n>_key_nav`, `cockpit_mfd_<n>_key_map`, `cockpit_mfd_<n>_key_range_down`, `cockpit_mfd_<n>_key_range_up`, `cockpit_mfd_<n>_rocker_power`, `cockpit_mfd_<n>_rocker_bright`, `crate<n>`, `ration<n>`, `ornament`, `cupola_mg`, `collective_<side>`, `cyclic_<side>_pitch`, `cyclic_<side>_roll`, `decor_rear<n>`, `dz_front`, `dz_<side>`, `engine_<side>`, `exit_door_front_<side>`, `fender_rear_<side>`, `fiber_exit`, `gear`, `hull_deck`, `hull_nose`, `hull_stowage`, `launcher_<side>`, `lift_<side>`, `lift_<side><n>`, `mast`, `mast_head`, `movable`, `movable<n>`, `mud_flap_<side>_rear`, `net_<side>`, `plane`, `rear`, `seat_<side>`, `seat_mid`, `sep_turret_<side>`, `sponson_<side>`, `step_<side>`, `stop_<side>_inner`, `stop_<side>_outer`, `tow`, `track_<side>`, `trunk`, `turret_basket`, `turret_bin_<side>`, `turret_block_<side>`, `turret_front_<side>`, `turret_skirt`, `ventral` |
| Hand bone | `acog_top_rail`, `additional_mag_extended`, `additional_mag_standard`, `mag_extended`, `mag_standard`, `mag_50`, `ak74_default`, `G3_default_body`, `ammo<n>_swing`, `ammo_tab_swing`, `body`, `bolt_cover`, `bolt_pull`, `bolt_release_l`, `bone<n>`, `bullet<n>`, `bullet_and_hand`, `cover`, `cover_riser`, `feed_tray`, `flap_<side>`, `forward_assist`, `gp25`, `gun_and_righthand`, `magazine<n>`, `pbs4`, `peq15_illum`, `peq15_ir`, `peq15_vis`, `pt3`, `pt3_hinge`, `putnik`, `rail_mount`, `rail_mount_aim`, `rail_mount_dot`, `righthand_fix`, `rk1`, `rk3`, `root`, `screen`, `screen_camera`, `side_sight`, `springplate`, `vog` |
| Seat | `left`, `mid` |
| Mount | `bay`, `hook`, `pod`, `tubes_<side>` |
| Zone | `board_door_<door>`, `door_<door>_handle`, `cab_lamp`, `<side>_mount`, `seat_<side>` |
| Action | `cab_lamp`, `camera`, `flight_controls`, `warning_reset`, `level_camera` |
| Mechanism | `cab_lamp`, `flight_controls`, `engine_1_tone`, `engine_2_tone`, `cockpit_mfd_<n>_page`, `cockpit_mfd_<n>_power`, `cockpit_mfd_<n>_range`, `cockpit_mfd_<n>_brightness`, `cockpit_mfd_<n>_key_pfd`, `cockpit_mfd_<n>_key_eicas`, `cockpit_mfd_<n>_key_nav`, `cockpit_mfd_<n>_key_map`, `cockpit_mfd_<n>_key_range_down`, `cockpit_mfd_<n>_key_range_up`, `cockpit_mfd_<n>_rocker_power`, `cockpit_mfd_<n>_rocker_bright` |
| Hand slot | `display` |

### Old names

These names stay in the crafts that have them. Do not use them in a new model.

| Kind | Name | Craft | Use |
|---|---|---|---|
| Bone | `camera_block_Y` | `mavic` | `camera_pos` |
| Bone | `wheel_fl`, `wheel_fr`, `wheel_nose` | `lytui_drun` | `wheel_<side>_back`, `wheel_front` |
| Bone | `nurs_<side>` | `fp1` | `pylon_<side>` |
| Bone | `barrel_30mm`, `firepos_30mm` | `zbd04a` | `barrel_autocannon`, `firepos_autocannon` |
| Bone | `rws`, `rws_gun` | `ztz99a` | `rws_yaw`, `rws_pitch` |
| Hand bone | `Bolt` | `mp155` | `bolt` |
| Hand bone | `suppressor` | `mk18` | `muzzle_suppressor` |
| Seat | `crows` | `m1a2sep` | `gunner_rws` |
| Seat | `module` | `typhoon30` | `gunner` |
| Mount | `cannons` | `pantsir` | `cannon` |
| Mount | `kab` | `forpost` | `payload` |
| Hand slot | `sight` | `m4a1` | `optic` |
| Model file | `fp1_drun` | `fp1`, `test_target` | `fp1` |
| Model file | `fpv_7d` | `default`, `fpv_fiber`, `thermal` | `default` |
| Model file | `dji_mavic_3pro` | `mavic` | `mavic` |
| Model file | `orlan` | `orlan10` | `orlan10` |

## How to change a document of a different pack

A patch changes some keys of a document and keeps all its other keys. You do not copy the document.
When its author makes a new version, your patch applies to the new version.

Use `From` for a new craft that is almost the same as a present craft. Use a patch when the present craft must change.

### Write a patch

1. Find the document: its pack, its folder and its id. `data/breakline/platforms/m1a1.json` is the document
   `breakline:m1a1` in the folder `platforms`.
2. Add the pack to `After` in your `mcs-pack.json`.
3. Make the file `data/<your pack>/patches/<folder>/<name>.json`. `<folder>` is the folder of the document.
   `<name>` is free.
4. Write the key `Target` with the id of the document. Then write only the keys that change.

```json
// data/demo/patches/platforms/m1a1.json
{
  "Target": "breakline:m1a1",
  "General": { "Name": "M1A1 Training Tank" },
  "Weapons": { "Supply": { "coax": { "Rounds": 200 } } }
}
```

The keys are those of the folder in [pack-format](pack-format). None of them is required.
The schema for an editor is `pack-format/schema/patches/<folder>.schema.json`.

### What a key does

A patch uses the merge of `From`.

| Write | Result |
|---|---|
| An object | Its keys go into the object of the document |
| A list or a value | It replaces the list or the value of the document |
| An object in place of a list whose rows have an `Id` | It changes the rows by their `Id`. `null` removes a row. A new `Id` adds a row at the end |
| `null` | It removes the key of the document. The default of the key then applies |
| `"..."` as the first row of a list | The rows of the document stay, and your rows come after them. If the document does not have this list, the game stops: write the list without `"..."` |

- The folders `cues`, `presets/shakes` and `presets/armor` have a limit. If the target starts from a different document with `From`,
  a patch cannot use `null` there.
  It also cannot add rows to a list that only the other document has. Write the full value.
- If the target is a preset with `From` and its list starts with `"..."`, a patch cannot change one row of this list. Write the full list.
- You cannot change one row of a list whose rows have no `Id`. Write the full list, or add rows with `"..."`.
- A text with languages is an object. `{"en": "Tank"}` changes only the English text. `"Tank"` replaces the text in all languages.

```json
// data/demo/patches/platforms/m1a1_more.json
{
  "Target": "breakline:m1a1",
  "General": { "Short": null },
  "Use": {
    "Actions": [
      "...",
      { "Id": "lamp", "Key": "key.keyboard.j", "Label": "Lamp", "Press": "press", "Do": [{ "Set": { "lights": "next" } }] }
    ]
  }
}
```

### What changes with the document

- A document that starts from the target with `From` also changes. A patch of `breakline:m1a1` also changes `breakline:m1a2`.
  A key that the other document writes itself keeps its value.
- A patch of a document with `"Template": true` changes each document that starts from it.
- A patch of a shared document changes each user of it. A document in `cues`, `cue_sets` or `presets/<kind>` is a shared document.

```json
// data/demo/patches/presets/mounts/ak.json
{ "Target": "mcsp:aks74u_rifle", "RateOfFire": 700 }
```

### Files

A file or a sound with no prefix belongs to your pack, not to the pack of the document.
`"Texture": "textures/entity/m1_desert.png"` in a patch of the pack `demo` is `assets/demo/textures/entity/m1_desert.png`.
Write the prefix for a file of the other pack: `"breakline:textures/entity/ampv.png"`.

Write the prefix of each id in a patch, for example `"mcsp:545_7n6"`. An id with no prefix is an id of the pack of the document.

### The order of the patches

1. The game reads the document and its `From`.
2. It applies the patches in the load order of their packs. `After` in `mcs-pack.json` sets this order.
3. It applies the patches of one pack in the order of their names.

If two packs change one key, the pack that loads later has priority. One line in the log names the two packs and the
key. If the two packs add rows with `"..."`, all rows stay.

If the pack of the target is not installed, the game does not use the patch. One line in the log tells this. So your
pack can have patches for packs that a player does not always have.

`/mcs pack reload` reads the patches again.

### Errors

An error stops the start of the game. These are errors:

| Error | Correction |
|---|---|
| There is no `Target` | Write the id of the document |
| The pack of `Target` is installed, but it has no such document in this folder | Correct the id or the folder |
| The patch has `From` or `Template` | Remove the key |
| The patch uses `null` or `"..."` where the folder does not permit it (see "What a key does") | Write the full value |
| The folder below `patches` is unknown | Use the name of a folder of documents |
| The changed document is wrong, for example because of an unknown key | The text says `Changed by` and gives the file of the patch |

## Ragdoll skeletons

A skeleton gives a creature a physical body of the mod RagdollQuista (`ragdollquista`). The body falls, loses parts and stays as a corpse.
A creature with no skeleton keeps its vanilla death and knockback.

RagdollQuista has skeletons for the player, the zombies, the skeletons, the piglins, the villagers, the illagers and the enderman.
Write a skeleton for a creature of your mod, or change one of ours. You do not need Java or MCS.

### Which creature can have a skeleton

| Condition | If it is not so |
|---|---|
| The creature is a living entity | It gets no body |
| On 1.20.1 and 1.21.1, its model class is a `HumanoidModel` or a `HierarchicalModel`. From 26.1, each entity model is correct | The body moves, but the model does not follow it |
| The skeleton has the parts `head`, `torso`, `left_leg` and `right_leg`, and the joints `neck`, `left_hip` and `right_hip` | The creature gets a body only at its death. It does not fall while it is alive |

The arms are optional. A part with a different name, such as a tail, moves in the limits of its joint. It has no muscles.

### Make a skeleton

If the model of the creature has the shape of the player, this file is complete:

```json data/mymod/ragdoll/skeletons/guard.json
{ "Entities": ["mymod:guard"] }
```

1. Make the file `data/<your mod>/ragdoll/skeletons/<name>.json` in your jar or in a data pack.
2. Write the id of the creature in `Entities`.
3. If the shape is different, write `Parts`. Take the box, the pivot and the name of each part from the model.
4. If a pivot moved, write the same point in `Anchor` of its joint.
5. If the renderer of the creature changes the size of the model, write the same number in `Render.Scale`.
6. Load the world, or use `/reload`. Read the log: each error has the text `Ragdoll data <id>`, each warning `Ragdoll skeleton <id>`.
7. Press F3 + B. White boxes show the parts. Each box must lie on its part of the model.
8. Kill the creature with `/kill` and look at the corpse.

The server reads the files and sends them to its players. A player needs only the mod.

This creature has long arms and a tail, and its model is a `HierarchicalModel`. `left_leg` and `right_leg` have only a name,
so they are those of the humanoid:

```json data/mymod/ragdoll/skeletons/lizard.json
{
  "Entities": ["mymod:lizard"],
  "Parts": [
    { "Name": "head" },
    { "Name": "torso", "MassShare": 0.447 },
    { "Name": "left_arm", "Box": { "From": [-1, -2, -2], "To": [3, 16, 2] } },
    { "Name": "right_arm", "Box": { "From": [-3, -2, -2], "To": [1, 16, 2] } },
    { "Name": "left_leg" },
    { "Name": "right_leg" },
    { "Name": "tail", "ModelPart": "tail", "Pivot": [0, 11, 2], "MassShare": 0.05,
      "Box": { "From": [-1, 0, -1], "To": [1, 12, 1] }, "Rotation": [45, 0, 0] }
  ],
  "Joints": [
    { "Name": "neck" }, { "Name": "left_shoulder" }, { "Name": "right_shoulder" }, { "Name": "left_hip" }, { "Name": "right_hip" },
    { "Name": "tail", "Parent": "torso", "Child": "tail", "Anchor": [0, 11, 2],
      "Limits": { "Twist": [-10, 10], "Flexion": [-40, 40], "Abduction": [-30, 30] },
      "Tear": { "Impulse": 300, "Bleed": 0 } }
  ]
}
```

### Rules

- **An absent key is that of the humanoid.** The humanoid is in the last section.
- **A list replaces the full list.** If you write `Parts`, write each part that the creature has. The same is true for `Joints`, `Contacts` and `Zones`.
- **In a list, a name of the humanoid brings its values.** `{ "Name": "head" }` is the full head of the humanoid.
  A key that you write replaces the full value of that key. The keys that are absent in the new value have the default of the tables below.
- A part with a new name needs `Box` and `MassShare`. A joint with a new name needs `Parent`, `Child`, `Anchor` and `Limits`.
- The sum of `MassShare` of all parts is 1.
- One part is the root: no joint has it as `Child`. Each other part is the `Child` of one joint, or it has `FixedTo`.
- **A key with a wrong name gives a warning in the log.** It has no effect, and the skeleton loads. The warning names the nearest key.
- `From`, `Template` and the patches of MCS have no effect in a skeleton.
- A wrong value is an error in the log. The skeleton then does not load, or it loads without the wrong value. The game does not stop.

**The axes** are those of the model code of Minecraft. The unit is the pixel, and one block has 16 pixels.
X goes to the left side of the creature, so `left_arm` has a positive X. Y goes down: 0 is the neck of the player, and 24 is the ground. The front is -Z.

### Change one of our skeletons

Make a data pack with a file of the same path, for example `data/ragdollquista/ragdoll/skeletons/zombie.json`. Write the full skeleton: your file
replaces ours. A new version of the mod can change our file, and your file stays as it is.

Two skeletons can have the same creature. An id in `Entities` comes before a tag. If the two are equal, the first skeleton id of the alphabet applies.

### Reference

Lengths are in pixels of the model, angles in degrees, masses in kg, torques in N·m, blows in N·s and loads in N.
"Humanoid" in the column "If absent" tells that the value comes from the part or the joint of the humanoid with the same name.
If the humanoid does not have this name, the value after "else" applies.

#### The document

| Key | Value | If absent | Meaning |
|---|---|---|---|
| `Entities` | list of ids and `#tags` | empty | The creatures that have this skeleton |
| `Pose` | id | `ragdollquista:humanoid` | How the parts stand on a living creature. The values are below. An add-on can add one: RagdollApi.pose |
| `Profile` | id | `ragdollquista:humanoid` | The muscles and the reactions to a blow. This is the only profile for you: the format of a profile is not public |
| `Mass` | number, more than 0 | from the size | The mass of the body. If the key is absent, the mass is 98.5 kg for each cubic block of the hit box of the creature |
| `Parts` | list of parts | humanoid | The parts of the body |
| `Joints` | list of joints | humanoid | The joints. If the key is absent, the skeleton has each joint of the humanoid whose two parts it has |
| `Contacts` | list of contacts | humanoid | Which parts of one body touch each other |
| `Render` | object | see below | How the renderer of the creature puts the model in the world |

`Pose` is the animation of the model: the place of the hit boxes and the start of a fall come from it. The mod has these poses:
`ragdollquista:humanoid`, `ragdollquista:zombie`, `ragdollquista:drowned`, `ragdollquista:skeleton`, `ragdollquista:enderman`,
`ragdollquista:piglin`, `ragdollquista:villager` and `ragdollquista:illager`. They move the model parts `head`, `body`, the arms and the legs.
A different model part stays at its `Pivot` and `Rotation`. An unknown pose is an error, and the skeleton does not load.

#### A part

| Key | Value | If absent | Meaning |
|---|---|---|---|
| `Name` | text | required | The name of the part. A joint uses it |
| `ModelPart` | text | humanoid, else `Name` | The part of the model that this part moves. It is directly below the root of the model. For a `HumanoidModel`: `head`, `body`, `left_arm`, `right_arm`, `left_leg` or `right_leg` |
| `Box` | `From` and `To`, each `[x, y, z]` | humanoid, else required | The box of the part from its pivot, as in `addBox` of the model code |
| `Pivot` | `[x, y, z]` | humanoid, else `[0, 0, 0]` | The pivot of the part in the model when nothing moves |
| `Rotation` | `[x, y, z]` | humanoid, else `[0, 0, 0]` | The angles of the part in the model when nothing moves |
| `MassShare` | number, 0 or more | humanoid, else required | The share of the mass of the body |
| `Trim` | object | humanoid, else no trim | How much smaller the solid part is than its box |
| `FixedTo` | name of a part | absent | This part is fixed to the other part: the crossed arms of a villager on the torso. No joint can have it. The other part cannot be the `Child` of a joint |
| `Layer` | number, 0 or more | 0 | How far the outer layer of the skin lies over the box: 0.5 for a hat, 0.25 for a jacket |
| `Zones` | list of zones | humanoid, else empty | Places where an arrow or a round causes a different reaction |
| `Shed` | object or `false` | humanoid, else `false` | The helmet that a killing blow takes off this part |

| Key of `Trim` | Value | If absent | Meaning |
|---|---|---|---|
| `Inset` | number | 0 | Moves the inner side of the part away from the middle of the body. Then the two legs do not rub |
| `Clear` | number | the box stays | The solid part starts this far from the pivot |
| `Tip` | number | 0 | Cuts the far end. Use 2 for a leg that has a foot |

| Key of a zone | Value | If absent | Meaning |
|---|---|---|---|
| `Name` | text | required | The name of the zone |
| `Centre` | `[x, y, z]` | required | The centre, from the pivot of the part |
| `Radius` | number | required | The radius of the zone |
| `Reaction` | text | `Name` | The reaction of the profile. The profile has `heart` and `head`. A different text changes nothing |

| Key of `Shed` | Value | If absent | Meaning |
|---|---|---|---|
| `Slot` | `head` | required | The equipment slot. Only a helmet can come off |
| `Impulse` | number, more than 0 | required | The smallest blow that takes it off |
| `ImpulseScale` | number, 0 or more | 1 | How much of the blow the helmet gets |

The humanoid also has the parts `left_foot` and `right_foot`, but only for a skeleton that names them. A foot is the last 2 pixels of a leg.
It has a joint of its own. Use feet only for legs of 4 x 12 x 4 pixels. Give each leg
`"MassShare": 0.147, "Trim": { "Inset": 0.25, "Tip": 2 }`, and add the joints `left_ankle` and `right_ankle`.

#### A joint

| Key | Value | If absent | Meaning |
|---|---|---|---|
| `Name` | text | required | The name. The muscles know only the names of the humanoid |
| `Parent` | name of a part | humanoid, else required | The part nearer to the root |
| `Child` | name of a part | humanoid, else required | The part that hangs on the joint |
| `Anchor` | `[x, y, z]` | humanoid, else required | The point of the joint in the model when nothing moves. It is usually the `Pivot` of the child |
| `Limits` | object | humanoid, else required | How far the joint turns |
| `MaxTorque` | object | humanoid, else no torque | The strength of the muscles |
| `Tear` | object | humanoid, else never | When the part comes off |
| `Slide` | object | no slide | Lets the child move along the limb on a spring, as a knee does. The hips of our villagers and piglins have it |

| Key of `Limits` | Value | If absent | Meaning |
|---|---|---|---|
| `Twist` | `[min, max]`, -180 to 180 | required | The turn about the length of the limb |
| `Flexion` | `[min, max]`, -180 to 180 | required | Positive: the far end goes to the front. Negative: it goes to the rear |
| `Abduction` | `[min, max]`, -180 to 180 | required | Positive: the far end goes away from the middle of the body. The game mirrors it for an `Anchor` with a negative X |

| Key of `MaxTorque` | Value | If absent | Meaning |
|---|---|---|---|
| `Twist` | number | required | The largest torque about the length of the limb |
| `Flexion` | number | required | The largest torque to the front and to the rear |
| `Abduction` | number | required | The largest torque to the side |
| `Extension` | number | `Flexion` | The torque to the rear. The larger of `Flexion` and `Extension` applies in the two directions |

| Key of `Tear` | Value | If absent | Meaning |
|---|---|---|---|
| `Impulse` | number | required | One blow of this size takes the part off |
| `Chance` | number, 0 to 1 | 0 | The probability that a smaller blow takes it off |
| `Load` | number | never | A pull of this size takes it off |
| `LoadSeconds` | seconds | 0.25 | How long the pull must stay |
| `Wear` | number | never | The sum of the blows of arrows, rounds and fragments that takes it off |
| `Lethal` | `true` or `false` | `false` | The creature dies when the part comes off. A pull does not take off such a part |
| `Bleed` | seconds | 0 | The creature dies this long after the loss. 0: it lives |

- Only a part at the end of the body comes off: a part that is not the `Parent` of a joint. A foot goes with its leg.
- The profile multiplies a blow before the game compares it with `Impulse`. A round has a large factor, so 400 is correct for the limbs of a humanoid.
- To keep a part on against blows, write `"Tear": { "Impulse": 1000000000 }`. With the server setting `tearOff = false`, no part comes off.
- `Tear` does not stop a mod that takes a part off itself. BloodQuista does this after a number of hits. To stop it, see [A creature that loses no limb](#a-creature-that-loses-no-limb).
- A mod can keep a stump of a lost limb on the body. BloodQuista does this.

| Key of `Slide` | Value | If absent | Meaning |
|---|---|---|---|
| `Min` | metres, 0 or less | required | How much shorter the limb gets |
| `Max` | metres, 0 or more | required | How much longer the limb gets |
| `Stiffness` | N/m, 0 or more | required | The spring |
| `Damping` | N·s/m, 0 or more | required | The damper |
| `MaxForce` | N, 0 or more | required | The largest force of the spring |

#### A contact

| Key | Value | If absent | Meaning |
|---|---|---|---|
| `Parts` | list of two part names | required | The two parts |
| `Collide` | `true` or `false` | `true` | Whether they touch each other |

Two parts that are not in the list touch each other, unless a joint connects them.
If you write `Parts` without an arm or a leg of the humanoid, write `Contacts` too. A contact with an unknown part is an error.

#### Render

The values are those of the renderer of the creature. A different value moves the boxes away from the model.

| Key | Value | Meaning |
|---|---|---|
| `Scale` | number | The scale of the model: 0.9375 for the player and the villager |
| `Scales` | map of entity ids to numbers | A different scale for some of the creatures: `{ "minecraft:husk": 1.0625 }` |
| `Lean` | `true` or `false` | The body lies down when it swims or glides, as the player does |
| `CrouchDrop` | blocks | How far the model goes down when the creature sneaks |
| `Baby` | object | The shape of a baby |
| `BlendSeconds` | seconds | How long the change from a body that stood up to the vanilla animation takes |
| `Cuts` | list of cuts | Cubes that the legs divide, such as a robe |

| Key of `Baby` | Value | Meaning |
|---|---|---|
| `Scale` | number | The scale of the full model |
| `HeadScale` | number | The scale of the part `head` |
| `HeadShift` | `[x, y, z]` | The shift of the part `head` |
| `BodyScale` | number | The scale of the other parts |
| `BodyShift` | `[x, y, z]` | The shift of the other parts |

| Key of a cut | Value | If absent | Meaning |
|---|---|---|---|
| `ModelPart` | text | required | The part of the model that has the cube. A `/` goes to a child: `body/jacket` |
| `Cube` | number | 0 | The number of the cube in that part |
| `At` | number | required | The height of the cut, down from the pivot of the model part |
| `Above` | name of a part | `torso` | The part that carries the piece above the cut |
| `Left` | name of a part | `left_leg` | The part that carries the left half below the cut |
| `Right` | name of a part | `right_leg` | The part that carries the right half below the cut |

This `Render` is equal to an absent one:

```json render
{
  "Scale": 1, "Scales": {}, "Lean": false, "CrouchDrop": 0, "BlendSeconds": 1, "Cuts": [],
  "Baby": { "Scale": 1, "HeadScale": 0.75, "HeadShift": [0, 16, 0], "BodyScale": 0.5, "BodyShift": [0, 24, 0] }
}
```

### The humanoid

This skeleton is equal to `{}`. Copy a part or a joint from it when you want to change one value.

```json humanoid
{
  "Parts": [
    { "Name": "head", "ModelPart": "head", "Pivot": [0, 0, 0], "Rotation": [0, 0, 0], "MassShare": 0.081,
      "Box": { "From": [-4, -8, -4], "To": [4, 0, 4] }, "Trim": {}, "Shed": false,
      "Zones": [{ "Name": "head", "Centre": [0, -4, -2], "Radius": 4 }] },
    { "Name": "torso", "ModelPart": "body", "Pivot": [0, 0, 0], "Rotation": [0, 0, 0], "MassShare": 0.497,
      "Box": { "From": [-4, 0, -2], "To": [4, 12, 2] }, "Trim": {},
      "Zones": [{ "Name": "heart", "Centre": [2, 5, -2], "Radius": 2.8 }] },
    { "Name": "left_arm", "ModelPart": "left_arm", "Pivot": [5, 2, 0], "Rotation": [0, 0, 0], "MassShare": 0.05,
      "Box": { "From": [-1, -2, -2], "To": [3, 10, 2] }, "Trim": { "Inset": 0.5, "Clear": 0 } },
    { "Name": "right_arm", "ModelPart": "right_arm", "Pivot": [-5, 2, 0], "Rotation": [0, 0, 0], "MassShare": 0.05,
      "Box": { "From": [-3, -2, -2], "To": [1, 10, 2] }, "Trim": { "Inset": 0.5, "Clear": 0 } },
    { "Name": "left_leg", "ModelPart": "left_leg", "Pivot": [1.9, 12, 0], "Rotation": [0, 0, 0], "MassShare": 0.161,
      "Box": { "From": [-2, 0, -2], "To": [2, 12, 2] }, "Trim": { "Inset": 0.25 } },
    { "Name": "right_leg", "ModelPart": "right_leg", "Pivot": [-1.9, 12, 0], "Rotation": [0, 0, 0], "MassShare": 0.161,
      "Box": { "From": [-2, 0, -2], "To": [2, 12, 2] }, "Trim": { "Inset": 0.25 } }
  ],
  "Joints": [
    { "Name": "neck", "Parent": "torso", "Child": "head", "Anchor": [0, 0, 0],
      "Limits": { "Twist": [-70, 70], "Flexion": [-60, 50], "Abduction": [-45, 45] },
      "MaxTorque": { "Twist": 90, "Flexion": 90, "Abduction": 90 },
      "Tear": { "Impulse": 1500, "Lethal": true, "Wear": 120 } },
    { "Name": "left_shoulder", "Parent": "torso", "Child": "left_arm", "Anchor": [5, 2, 0],
      "Limits": { "Twist": [-70, 90], "Flexion": [-50, 170], "Abduction": [-30, 170] },
      "MaxTorque": { "Twist": 70, "Flexion": 110, "Abduction": 90, "Extension": 120 },
      "Tear": { "Impulse": 400, "Load": 6000, "Bleed": 12 } },
    { "Name": "right_shoulder", "Parent": "torso", "Child": "right_arm", "Anchor": [-5, 2, 0],
      "Limits": { "Twist": [-70, 90], "Flexion": [-50, 170], "Abduction": [-30, 170] },
      "MaxTorque": { "Twist": 70, "Flexion": 110, "Abduction": 90, "Extension": 120 },
      "Tear": { "Impulse": 400, "Load": 6000, "Bleed": 12 } },
    { "Name": "left_hip", "Parent": "torso", "Child": "left_leg", "Anchor": [1.9, 12, 0],
      "Limits": { "Twist": [-40, 45], "Flexion": [-30, 120], "Abduction": [-30, 45] },
      "MaxTorque": { "Twist": 100, "Flexion": 150, "Abduction": 140, "Extension": 250 },
      "Tear": { "Impulse": 400, "Load": 6000, "Bleed": 12 } },
    { "Name": "right_hip", "Parent": "torso", "Child": "right_leg", "Anchor": [-1.9, 12, 0],
      "Limits": { "Twist": [-40, 45], "Flexion": [-30, 120], "Abduction": [-30, 45] },
      "MaxTorque": { "Twist": 100, "Flexion": 150, "Abduction": 140, "Extension": 250 },
      "Tear": { "Impulse": 400, "Load": 6000, "Bleed": 12 } }
  ],
  "Contacts": [
    { "Parts": ["left_arm", "torso"] }, { "Parts": ["right_arm", "torso"] }, { "Parts": ["left_leg", "right_leg"] },
    { "Parts": ["left_leg", "torso"], "Collide": false }, { "Parts": ["right_leg", "torso"], "Collide": false },
    { "Parts": ["head", "torso"], "Collide": false }
  ]
}
```

## Blood and wounds

The mod BloodQuista (`bloodquista`) shows wounds on a body where a blow goes in. The wounds stay on a corpse and on a limb that comes off.
You write JSON and pictures. You do not need Java or MCS.

| Document | Path | What it says |
|---|---|---|
| Body | `data/<your mod>/blood/bodies/<name>.json` | How one group of creatures is wounded |
| Wound | `data/<your mod>/blood/wounds/<name>.json` | One kind of wound: the blows that make it, and its look |

Put each file in your jar or in a data pack. The server reads the files and sends them to its players.
A player needs only the mod. Your own pictures and colours must be in the game of the player: in your jar or in a resource pack.

### Which creature gets wounds

- For a wound by a blow, the creature must have a physical body of RagdollQuista: [Ragdoll skeletons](#ragdoll-skeletons).
  The animals have no skeleton, so a cow, a pig and a chicken get no wounds.
- A creature that no body document names uses the humanoid, so it gets wounds.
- On Minecraft 1.20.1 and 1.21.1, wounds show only on a `HumanoidModel` or a `HierarchicalModel` of the game.
- A player gets wounds too. They stay until the player dies, and after that the body has them. A new life starts with no wounds.
- A blow makes a wound only if a wound document has its cause. BloodQuista has arrows and blasts. MCS adds rounds, fragments and blasts.

### Tasks

Each block below is a complete file. Change `mymod` and the ids of the creatures.
A top key that is absent in a body document has the value of [the humanoid](#the-humanoid-1).

#### A new creature with clothes

```json data/mymod/blood/bodies/guard.json
{
  "Entities": ["mymod:guard"],
  "Clothes": { "Worn": true, "Sleeves": ["right_arm", "left_arm"] }
}
```

A hole in clothes has no blood. A hole in a bare hand has blood. The key [`Head`](#head) tells what shows on the head.

#### A creature with no blood

```json data/mymod/blood/bodies/golem.json
{ "Entities": ["mymod:golem"], "Blood": "" }
```

A hole has the colour of the creature, also on the head. The pictures of `Digs`, `Head` and `Limbs.Art` do not show, and the head loses no piece.
A limb comes off at its joint, so no stump stays. `Cut` has no effect.

#### Blood of a different colour

```json data/mymod/blood/bodies/alien.json
{ "Entities": ["mymod:alien"], "Blood": "green" }
```

BloodQuista has the rows `red`, `green`, `blue`, `purple` and `orange`. For your own colour, see [Pictures and colours](#pictures-and-colours).
`Blood` colours the holes in skin, the pieces and the dark layer behind a hole.
The pictures of `Digs`, `Head.Stages`, `Head.Brains`, `Head.Edge` and `Limbs.Art` keep their own colours, so give your own pictures there.
Your `Limbs` or `Head` block replaces the full block. Copy it from [the humanoid](#the-humanoid-1) and then change it.

#### A creature with no wounds

```json data/mymod/blood/bodies/statue.json
{ "Entities": ["mymod:statue"], "Wounds": false }
```

#### A creature that loses no limb

```json data/mymod/blood/bodies/knight.json
{ "Entities": ["mymod:knight"], "Limbs": {} }
```

An empty `Limbs` block has no `Parts`. RagdollQuista can still tear a limb off with a strong blow: see `Tear` in
[Ragdoll skeletons](#ragdoll-skeletons). The key `"KeepsLimbs": true` also stops only the loss by wounds, and only while the creature lives.

#### More or fewer hits for a limb

```json data/mymod/blood/bodies/brute.json
{
  "Entities": ["mymod:brute"],
  "Limbs": { "Parts": ["right_leg", "left_leg", "right_arm", "left_arm"], "Hits": 16 }
}
```

The humanoid has 8. Write `Parts` again, because your block replaces the full block.
A blast counts as more than one hit. A part gets no new wound after `woundsMax` hits, so keep `Hits` at or below it (default 128).

#### A different hole

```json data/mymod/blood/bodies/ogre.json
{
  "Entities": ["mymod:ogre"],
  "Holes": { "round": [[" 11 ", "1001", " 11 "]] },
  "Tints": [0.42, 0.74],
  "Reds": [0, 1]
}
```

Level 0 takes the first entry of `Tints` and of `Reds`, level 1 takes the second.
Your `Holes` replaces all holes of the humanoid. A wound with the `Hole` `fragment` or `blast` then takes `round`.
To add a hole for one round only, copy all `Holes` of the humanoid and add your own name to it. Then write this name in `Hole` of the wound document.
To show it on all creatures, do this in a copy of [the humanoid](#the-humanoid-1): `data/bloodquista/blood/bodies/humanoid.json` in a data pack.
Our documents for players and villagers have no `Holes`, so they take it too.

#### No pieces that fly off

```json data/mymod/blood/bodies/wisp.json
{ "Entities": ["mymod:wisp"], "Scraps": {} }
```

To give fewer pieces for one kind of wound only, write `"Crumbs": false` in the wound document.

#### A new round

This MCS round goes less far through a body than other rounds. The text after `mcs:projectile/` is the id of the round.

```json data/mymod/blood/wounds/slug.json
{ "Causes": ["mcs:projectile/mymod:slug"], "Through": 0.3 }
```

#### A round with its own hole

Buckshot stays in the body and makes the small hole of a fragment.

```json data/mymod/blood/wounds/buckshot.json
{ "Causes": ["mcs:projectile/mymod:buckshot"], "Hole": "fragment", "Exits": false }
```

#### A different blast

A blast hits all of a part at once, so it counts as more than one hit. This file in a data pack replaces the wound of all blasts of MCS.
With this file, the body and the limbs need a stronger blast. MCS has `[250, 560]` for the body and `[250, 650]` for the limbs, with 12 `Hits` for each.
For TNT and creepers, replace `data/bloodquista/blood/wounds/explosion.json`.

```json data/mcs/blood/wounds/blast.json
{
  "Causes": ["mcs:blast"],
  "Hole": "blast", "Exits": false, "Crumbs": false, "Cut": [0, 0],
  "Wave": { "Parts": { "head": { "Tear": [450, 2400], "Hits": 10 }, "*": { "Tear": [400, 1200], "Hits": 12 } } }
}
```

#### A charge with its own wound

One mine gets a larger wound than other blasts. The text after `mcs:blast/` is the id of the round that explodes. For a mine, it is the value of its key `Round`. If charges explode as one, it is the id of the heaviest.

```json data/mymod/blood/wounds/big_mine.json
{
  "Causes": ["mcs:blast/mymod:big_mine"], "Hole": "blast", "Exits": false, "Crumbs": false, "Cut": [0, 0],
  "Wave": { "Parts": { "*": { "Tear": [200, 500], "Hits": 16 } } }
}
```

#### Test a document in the game

1. Make the folder `<world>/datapacks/mytest` with a `pack.mcmeta`, as in [First pack](#your-first-pack).
2. Put your file at its `data/...` path in that folder.
3. Type `/reload`. The old wounds then use the new documents too.
4. Find `Loaded <n> blood bodies, <n> kinds of wounds` in the log. A document with an error is not in these numbers.
5. Find `Blood data <id>` in the log of the server. This line tells you the error, or the warning for an unknown key.
6. Hit a new creature. It has no old wounds.

If no wound appears, check the [settings](#settings). For pictures and colours, use a resource pack and press F3+T.

### The body document

A top key that is absent has the value of the humanoid. A key that you write replaces the full value: the game does not join objects or lists.
In a block such as `Head`, an absent key has the default of the tables below, not the value of the humanoid.
A key with a wrong name has no effect, and the document loads. This applies to each block and also to a wound document.
The log gives a warning with the nearest name: `Unknown key "Stags" in the block "Head". Use "Stages".` A wrong value gives an error, and the document does not load.

Two documents can name one creature. The first document id of the alphabet applies. An id in `Entities` comes before a tag.
To change our document, use a file of the same path in a data pack.

A model part has a name, for example `nose`. Its path starts at the top of the model: `head/nose`.
For a top part, such as `head` or `right_leg`, the name and the path are equal.

| Key | Value | Meaning |
|---|---|---|
| `Entities` | list of ids and `#tags`, each with its mod | The creatures of this document |
| `Wounds` | true or false | false: these creatures get no wounds |
| `KeepsLimbs` | true or false | true: a creature loses no limb by its wounds while it lives, as a player. The body that stays after the death can lose a limb |
| `Fixed` | list of lists of part names | The parts of one list do not move against each other. A round goes through all of them |
| `Blood` | name of a colour row | Empty: no blood. A hole then has the colour of the creature |
| `Holes` | name to list of stamps | The hole of each kind of wound: `round`, `fragment`, `blast` or your own name. A wound document selects one with `Hole`. A head has them for the rounds of `Dark` and for each round that opens no picture |
| `Tints` | list of numbers | The brightness of each level against the clothes round the hole |
| `Reds` | list of numbers, 0 or more | The number of the red of each level in skin, from 0, in the colour row |
| `Reach` | pixels | Rounds this near to each other on one side open the body deeper |
| `Clothes` | block | What of the creature is clothes |
| `Breaks` | part name to hits | The part is gone after this number of hits. Use it for a small part on the head, such as a nose. 0: never |
| `Centre` | `[column, row]` | The pixel of the pictures of `Digs` where the hole is |
| `Digs` | part name to list of stages | The wounds that rounds open in the body. `*` is for each other part |
| `Limbs` | block | The limbs that rounds tear off |
| `Head` | block | How the head opens |
| `Scraps` | block | The small pieces that fly off where a round hits |

One stamp is rows of text. All rows of a stamp have the same length.
The hit is in the middle: in a stamp of 5 x 4 it is at character 3 of row 3.

- A digit is a level. In clothes it has the colour round the hole with its `Tints`. In skin it has its `Reds`. Where two holes meet, the darker level shows.
- A small letter is a scorched pixel: `a` is level 0, `b` is level 1. The pixel keeps its own colour with the `Tints` of the level. It shows only in clothes.
- A space is a pixel that does not change.

Each level needs its entry in `Tints` and in `Reds`. If a creature has no stamps for a `Hole`, it takes the stamps of `round`.

#### `Clothes`

| Key | Value | Default | Meaning |
|---|---|---|---|
| `Worn` | true or false | false | true: all of the creature is clothes, but not the bare rows of a sleeve. false: nothing is clothes, and `Sleeves` has no effect. The head does not use this key |
| `Sleeves` | list of part names | empty | The parts that end in a bare hand |

#### A stage of `Digs` and of `Head.Stages`

| Key | Value | Default | Meaning |
|---|---|---|---|
| `Hits` | number | 2 | The rounds near one point that open this picture. Each stage needs more hits than the one before |
| `Art` | picture name | required | The picture |
| `Centre` | `[column, row]` | that of the head | Only for `Head.Stages`. The pixel of the picture where it has its hole |
| `Inside` | true or false | false | Only for `Digs`. The picture stays at its place in the body, and each round shows the part near it. Only on the front |

#### `Limbs`

| Key | Value | Default | Meaning |
|---|---|---|---|
| `Parts` | list of part paths | empty | The limbs that can come off |
| `Crossed` | list of part paths | empty | The parts that are two crossed arms, as those of a villager. The cube between the two sleeves goes, and the sleeves stay. The humanoid does not use this: the arms of a villager stay |
| `Hits` | number, 1 or more | 8 | The hits in one limb that tear it off |
| `Cut` | `[from, to]`, between 0 and 1 | `[0.6, 0.67]` | Where the limb tears, as a share of its length from the body. The hits select the place in this range. The default is just below the knee and the elbow, so these stay on the body |
| `Trunk` | part path | `body` | The part whose clothes hang over the limbs. A stump keeps its share of them |
| `Art` | picture name | `limb` | The picture of the torn end of a limb ([Pictures and colours](#pictures-and-colours)) |

A limb of `Parts` comes off only from a creature that has its physical body: fallen or dead.
It must be a part of the skeleton, and no other part can hang on it. A foot on a leg is permitted.
The stump stays on its joint and moves with the body. Its physical length is the first number of `Cut`, or the place that the `Cut` of the wound gives. It is at most 0.9 of the limb.
Crossed arms are gone from the picture at once, also on a creature that stands. Nothing falls to the ground.
The setting `woundsLimbs` stops it.

#### `Head`

| Key | Value | Default | Meaning |
|---|---|---|---|
| `Part` | part path | `head` | The head |
| `LiningInset` | pixels | 0.5 | The depth of the dark layer behind a hole |
| `Centre` | `[column, row]` | `[5, 3]` | The pixel of the face where the pictures have their hole |
| `Reach` | pixels | 3.5 | Hits this near to each other make one wound |
| `Dark` | 0 to 100 | 0 | The first rounds near one point that make only a dark hole in the colour of the skin where they go in, as in clothes. They do not count for `Stages`. A round that goes out of the head counts at once |
| `Stages` | list of stages | empty | The pictures that the hits in one place add. The next stage comes at the place of the wound that is there |
| `Chunks` | block | see below | How the head goes in pieces |
| `BrainDown` | pixels | 2 | The place of the brain under the top of the head |
| `Brains` | list of brains, at least one | no brain | The brain as the head opens |
| `Removes` | list of part names | empty | The parts that go when half of the top of the head is gone |
| `Edge` | picture name | `edge` | The picture of the torn edge round the pieces that a head lost |

A block of `Chunks`. A round that opens no new stage can take a piece:

| Key | Value | Default | Meaning |
|---|---|---|---|
| `From` | number | 20 | From this round in the head, each such round can take a piece. Before it, only a round at a place with more hits than the last stage needs can |
| `Every` | 1 to 100 | 2 | Each such number of these rounds takes one piece |
| `Pixels` | 1 or more | 28 | The pixels of one piece |
| `Neck` | 0 or more | 1 | The rows at the neck that stay |

An entry of `Brains`:

| Key | Value | Default | Meaning |
|---|---|---|---|
| `Hits` | number | 0 | The entry applies from this number: the stages of the head plus the pieces that it lost. 0 before the first piece |
| `Art` | picture name | empty | The picture of the brain. Empty: no brain |
| `Size` | `[width, height, depth]`, 1 to 64 | `[6, 4, 6]` | The size of the brain in pixels |

Each entry of `Brains` needs more `Hits` than the one before.

#### `Scraps`

A piece is a small flat picture that always looks at the camera. One pixel has the size of one pixel of the creature.

| Key | Value | Default | Meaning |
|---|---|---|---|
| `Skin` | list of pictures | empty | Pieces of the skin or the clothes |
| `Flesh` | list of pictures | empty | Pieces of flesh |
| `Brain` | list of pictures | empty | Pieces of the brain. They fly off when the brain shows |
| `Guts` | list of pictures | empty | Pieces of the guts. They fly off when a round opens a stage with `Inside` |
| `Crumbs` | list of pictures | empty | The smallest pieces |
| `Share` | 0 to 1 | 0.5 | The largest piece, as a share of the pixels that the round changed |
| `Speed` | 0 to 20 metres in a second | 2.6 | The speed of a piece at the start |
| `Particle` | block | empty | How a piece falls, lies and fades. It has the keys of an MCS [particle](pack-format/particles.md) |

One picture is rows of text with 1 to 4 characters, in 1 to 4 rows.
The letter `a` is the colour of the skin or the clothes round the wound, and `b` is a darker one. A digit from 0 to 4 is a red of the colour row, and 0 is the darkest.
A space is a clear pixel.

- The more pixels a round changes, the larger its pieces are. Give each list pictures of different sizes. The game takes one of the largest that `Share` permits, or the smallest one.
- A round that opens the body deeper takes one piece of `Skin`, one of `Flesh` and two of `Brain` or `Guts`. If nothing inside shows, it takes a second piece of `Flesh` and one of `Crumbs`.
- These pieces fly out where the round goes out, in the direction of the round. When the round opens a head where it goes in, half of them fly out there.
- Each other hole, where a round goes in or out, gives one small piece of `Flesh`, `Brain` or `Guts` and one of `Crumbs`.
- A round that opens nothing gives pieces only for the first wound of its blow.
- The pieces of one hole fly in a wide cone. Where the round goes out, the middle of the cone is the line of the round.
- Where the round goes in, the middle of the cone points out of the body. A flat round leans it along the body.
- The particles of MCS draw the pieces. If MCS is not in the game, nothing flies off.
- At most 1000 pixels of pieces are in the air and on the ground. After that, the oldest pieces start to fade.
- `Lifetime` is how long a piece stays, and `OpacityFade` is the time at the end in which it becomes transparent.
- `Texture`, `TextureList`, `Color`, `ColorList`, `Scale` and `InheritedShare` of `Particle` have no effect: a piece has its own picture and speed.
- A wrong `Particle` block gives no pieces and one line in the log of the client.
- The pieces make no mark on blocks. With all lists empty, nothing flies off.

### The wound document

| Key | Value | Default | Meaning |
|---|---|---|---|
| `Causes` | list of causes, at least one | required | The blows that make this wound |
| `Through` | 0 to 2 metres | 0 | How far the blow goes on in the body after the hit. 0: only the part that it hit |
| `Paint` | id | `bloodquista:hole` | The look. This is the only one. A different id gives a warning in the log and has this look |
| `Hole` | name | `round` | The stamps in `Holes` of the creature |
| `Exits` | true or false | true | false: the blow stays in the body, so there is no hole where it goes out |
| `Crumbs` | true or false | true | false: a hole gives no small pieces. A wound that opens the body gives one piece of `Skin` and one of what is inside |
| `Cut` | `[from, to]`, 0 to 0.9 | none | Where a limb comes off when its last wound is of this kind, as a share of its length from the body. With 0, all of the limb comes off. A share under 0.05 counts as 0. Each wound selects its own place in the range. With no value, the `Cut` of `Limbs` applies |
| `Wave` | block | none | For a blow that hits all of a part at once, as a blast does. With no block, a blow is one hit |

A blow gives one wound to each part on its line, up to `Through`. The parts of one `Fixed` list get one wound together.

A block of `Wave`:

| Key | Value | Default | Meaning |
|---|---|---|---|
| `Parts` | part name to block | required | How strong the blow must be for this part. `*` is for each other part. A part with no block gets no wound |
| `Spread` | 0 to 16 pixels | 1.5 | How far the hits lie from the point of the blow |

A block of `Parts`:

| Key | Value | Default | Meaning |
|---|---|---|---|
| `Tear` | `[from, to]`, newton-seconds | `[250, 650]` | The strength of the blow on the joint of the part. At the first number it is no hit. At the second number it is the most hits. Between them, the hits increase evenly. The second number must be larger |
| `Hits` | 0 to 64 | 12 | The most hits |

The strength is that of `Tear` in the [skeleton of the body](#ragdoll-skeletons).
RagdollQuista tears a limb off when this strength is more than the `Impulse` of its joint.
A TM-62 has 570 on the body of a player at 3 metres, 375 at 4 metres and 122 at 10 metres (measured 2026-12-29).

#### Causes

A cause also applies to each cause that goes on after it with a `/`. So `mcs:projectile` is each MCS round.
The longest cause has priority. Two documents with one cause: the first id of the alphabet applies.
The causes of RagdollQuista are `ragdollquista:melee`, `ragdollquista:arrow`, `ragdollquista:projectile`, `ragdollquista:explosion`, `ragdollquista:fall` and `ragdollquista:generic`.
`arrow` is for arrows. `projectile` is for each other thing that flies, for example a trident.
The causes of MCS are `mcs:projectile/<id>`, `mcs:fragment/<id>` and `mcs:blast/<id>`, with the id of the round. With no id, the cause is `mcs:fragment` or `mcs:blast`.
A different cause makes a wound only from Java: Use BloodQuista.

### Pictures and colours

The pictures are resource files of your mod or of a resource pack: `assets/<ns>/blood/<name>`. A name with no `<ns>` is of `bloodquista`.
In `Art` of `Digs` and of `Head.Stages`, `mymod:body1` is the file `assets/mymod/blood/body1-red.png`. The other names have no ending.

The ends `-red` and `-cut` are part of the file name, also for blood that is not red. `Centre` counts from 0 at the top left.

| File | Size | Content |
|---|---|---|
| `<art>-red.png` for `Digs` | a front of a body, 8 x 12 | The pixels of the blood. A clear pixel changes nothing. The pixel at `Centre` goes to the hit, on each part. Pixels past an edge go onto the next side |
| `<art>-red.png` for `Head.Stages` | 64 x 64 | The head of a villager at 0,0: 8 wide, 8 deep and 10 high, unfolded as the game does. Its face starts at 8,8. On a head 8 high, the picture lies the same from the top |
| `<art>-cut.png` for `Head.Stages` | 64 x 64 | The same layout. A pixel that is not clear is lost. A head stage needs the two files |
| `<art>.png` for `Brains` | a cube at 0,0 | The brain, unfolded as the game does with the `Size` of its entry: 2 x (width + depth) wide, depth + height high |
| `<name>.png` for `Head.Edge` | 16 x 4 | The torn edge of a head. Row 0 is next to the lost pixels. Each next row is one pixel farther. Columns 0 to 15 go over the face and the left side of the head, from the right edge of the face. The other half has them in the opposite order. A clear pixel changes nothing |
| `<name>.png` for `Limbs.Art` | 16 x 16 | The torn end of a limb. The columns go round the limb: its right side, front, left side and back, with 4 each. Rows 0 to 2: the stump, from the tear to the body. Rows 4 and 5: the torn limb, from the tear. Columns 0 to 3 of rows 8 to 11: the flesh. The game reads no other pixel |

A resource pack can replace each picture of BloodQuista.
A picture that is absent gives an error in the log of the client, and its wounds do not show.

The colours are in `assets/<ns>/blood/colours.json`. A row is a list of `[red, green, blue]` from dark to light.
`"Blood": "red"` takes the row `red` of `bloodquista`. Write 5 colours in a row, because the humanoid uses the numbers 0 to 4.
An absent row gives an error in the log of the client, and the holes in skin then have no red.

```json colours
{ "tar": [[10, 10, 10], [30, 30, 30], [50, 50, 50], [70, 70, 70], [90, 90, 90]] }
```

Write this file as `assets/mymod/blood/colours.json` and set `"Blood": "mymod:tar"`.

### Settings

The files are `config/bloodquista-server.toml` and `config/bloodquista-client.toml`. Each file tells the meaning and the default of each key.

- `woundsEnabled` (server): false stops new wounds.
- `woundsLimbs` (server): false: no limb comes off by its wounds, and crossed arms stay.
- `woundsMax` (server): the hits that one part of a body keeps.
- `drawEnabled` (client): false hides the wounds on this computer.

### The humanoid

This is the document `bloodquista:humanoid`. It gives each absent top key.

```json humanoid
{
  "Fixed": [["body", "arms"], ["head", "nose"]],
  "Blood": "red",
  "Holes": {
    "round": [
      ["     ", " 11  ", " 204 ", "  54 "],
      ["     ", "  12 ", " 204 ", "  54 "],
      ["     ", "  3  ", " 305 ", "  55 "],
      ["  22 ", " 212 ", " 104 ", "  54 "],
      ["   1 ", " 213 ", "11044", "  45 "],
      ["     ", "  3  ", " 305 ", "  5  "]
    ],
    "fragment": [
      ["   ", " 64", "   "],
      ["   ", "26 ", "  4"],
      [" 1 ", " 6 ", " 5 "],
      ["1  ", " 64", "   "],
      ["   ", "264", " 5 "],
      [" 12", " 6 ", "  4"]
    ],
    "blast": [
      ["  c    ", " cb c  ", "  bbbc ", "cbbbb  ", "  bbbc ", " c b   ", "   c   "],
      ["   c   ", " c bbc ", " cbbb  ", "  bbbbc", " cbb c ", "  cb   ", "    c  "],
      ["    c  ", "  cb   ", " bbbbc ", "c bbb  ", " cbbbc ", "   bc  ", "  c    "]
    ]
  },
  "Tints": [0.42, 0.74, 0.86, 1.03, 1.13, 1.22, 0.6],
  "Reds": [0, 1, 1, 1, 2, 3, 1],
  "Reach": 3,
  "Clothes": { "Worn": false, "Sleeves": ["right_arm", "left_arm"] },
  "Breaks": { "nose": 3 },
  "Centre": [3, 3],
  "Digs": {
    "body": [
      { "Hits": 3, "Art": "body1" },
      { "Hits": 5, "Art": "body2" },
      { "Hits": 8, "Art": "body3" },
      { "Hits": 10, "Art": "guts", "Inside": true }
    ],
    "*": [
      { "Hits": 3, "Art": "body1" },
      { "Hits": 5, "Art": "body2" }
    ]
  },
  "Limbs": { "Parts": ["right_leg", "left_leg", "right_arm", "left_arm"], "Hits": 8, "Cut": [0.6, 0.67], "Trunk": "body" },
  "Head": {
    "Part": "head",
    "LiningInset": 0.5,
    "Centre": [5, 3],
    "Reach": 3.5,
    "Dark": 2,
    "Stages": [
      { "Hits": 1, "Art": "hole1" },
      { "Hits": 2, "Art": "hole2" },
      { "Hits": 3, "Art": "hole3" },
      { "Hits": 5, "Art": "hole4" },
      { "Hits": 8, "Art": "head4", "Centre": [7, 3] },
      { "Hits": 10, "Art": "head5", "Centre": [7, 3] }
    ],
    "Chunks": { "From": 20, "Every": 2, "Pixels": 28, "Neck": 1 },
    "BrainDown": 2,
    "Brains": [
      { "Hits": 0, "Art": "brain", "Size": [6, 4, 6] },
      { "Hits": 9, "Art": "brain2", "Size": [6, 4, 3] },
      { "Hits": 11, "Art": "brain3", "Size": [6, 1, 6] },
      { "Hits": 16, "Art": "" }
    ],
    "Removes": ["hat_rim"]
  },
  "Scraps": {
    "Skin": [["a2"], ["aab", " 21"], ["aab ", " aab", " 221", "  1 "]],
    "Flesh": [["21"], ["22 ", "121"], ["22  ", "1232", " 211", " 1  "]],
    "Brain": [["43"], ["4", "3"], [" 44", "432"], ["44 ", "324", " 3 "], ["443 ", "4243", " 332"], ["44  ", "3244", "4432", " 34 "]],
    "Guts": [["43"], ["443", " 34"], ["444 ", "3344", "  43"]],
    "Crumbs": [["ab"], ["a", "2"]],
    "Share": 0.5,
    "Speed": 2.6,
    "Particle": {
      "Lifetime": 6, "LifetimeVariation": 1.5, "OpacityFade": 2,
      "Acceleration": [0, -9.8, 0], "HitboxSize": 0.125, "StopsOnGround": true
    }
  }
}
```

## Versions of the pack format

`tools/packformat/guide.py` makes this page. Do not edit it.

It tells what each version of MCS adds and changes for a pack. The newest version is first.

### To move a pack to a new version

1. Find the version of MCS that the pack has now. It is in `versionRange` of `mods.toml`.
2. Read each section above that version. Start with the oldest one.
3. Search the pack for each key of "Removed keys". Write the replacement.
4. Read "Keys with a different value or default". If the pack does not have the key, the new default applies.
5. Load the game. It lists each error that is still there, with its file and its key.
6. Write the new version in `versionRange`.

An AI can do steps 2 to 4: give it this page and all files of the pack.

### 1.0.0-beta.35 (2026-12-31)

- mcs, New: a weak radio signal breaks the picture of a remote craft. An analog picture gets snow, a digital picture gets blocks and stops. An author selects the kind and the strength: [The picture of a remote craft](#the-picture-of-a-remote-craft).
- mcs, Behaviour: the interference is also in the onboard view, which you open from the map. Before, only the goggles and the handset had it. With `"Interference": "none"` and `"FullResolution": true` a craft keeps its clear picture: [The picture of a remote craft](#the-picture-of-a-remote-craft).
- mcs, New: a player repairs a wheel, a track, a door or a turret from outside with a wrench. The place of a part that came off has a white outline: [Repair from outside](#repair-from-outside).
- mcs, New: a place, a time, an item and a list of effects make an action of your own: [An action of your own](#an-action-of-your-own).
- mcs, New: each action can have its own sounds, from its start to its end: [The sounds of an action](#the-sounds-of-an-action).
- mcs, New: an action can show a tool in the hand. The tool moves without an animation file: [The hands of an action](#the-hands-of-an-action).
- bloodquista, New: the mod BloodQuista shows the wounds of rounds, arrows, fragments and blasts on bodies and keeps them in the world. It needs RagdollQuista. Authors set wounds with JSON: [Blood and wounds](#blood-and-wounds).
- bloodquista, New: a creature can have its own pictures of a torn limb end and a torn head edge. An unknown key gives a warning in the log: [Blood and wounds](#pictures-and-colours).
- mcs, New: a blast and its fragments tell which charge exploded, so one mine can have its own wound: [A charge with its own wound](#a-charge-with-its-own-wound).
- ragdollquista, New: a misspelt key in a skeleton gives a warning with the nearest name: [Ragdoll skeletons](#ragdoll-skeletons).
- mcs, New: a mine can tear a track and take road wheels off a tracked vehicle. The wheels beside the mine stay bent: [A track that tears](#a-track-that-tears).
- mcs, New: `Detach.MaxThrowSpeed` is the greatest speed that an explosion gives a part that comes off: [Parts that come off](#parts-that-come-off).
- mcs, New: `Bone` of a row in `Model.Bones` can be a list, so all wheels of a vehicle need one row: [Parts that move](#parts-that-move).
- mcs, New: a tip can end when the player does what it says: [Tips on the screen](#tips-on-the-screen).
- mcs, New: a tip can ask for a slot of the held weapon and for its zoom: [Tips on the screen](#tips-on-the-screen).
- mcs, Behaviour: a ramp launches the craft of a pilot when the motor runs and the throttle is at `PilotThrottle` or above. Before, the pilot had to lower the throttle first: [An FPV drone with a wing](#an-fpv-drone-with-a-wing).
- mcs, New: `Detach.ImpactImpulse` breaks a part off a vehicle when another craft hits the part too hard: [Parts that come off](#parts-that-come-off).
- mcs, Fix: a door that came off does not stay usable at its old place. You cannot open it there, and it does not protect the crew: [Parts that come off](#parts-that-come-off).
- mcs, Behaviour: a hull with `BlastResistance` keeps a mine of no more than this mass from its crew: [Mass, armour and health](#mass-armour-and-health).
- mcs, Behaviour: the packs are in one creative tab "MCS". The items of each pack start on a new row. The packs Breakline and Steel Kimiros keep their own tabs: [The section in the creative tab](#the-section-in-the-creative-tab).
- mcs, Breaking: the mod does not draw the page `eicas`. It is a document of the Breakline pack. A pack without Breakline copies it to its own `pages`. The limits are in the document, not in the `Options` of the screen: [A page of a screen](#a-page-of-a-screen).
- mcs, New: each engine has the variable `engine_<n>_hp`, and a page reads its torque as `torque_<n>`: [Two engines](#two-engines).
- mcs, New: a page of a cockpit screen can be a document in `pages`. It has text, numbers, bars, dials and warnings: [A page of a screen](#a-page-of-a-screen).
- mcs, New: `PropStrike` has the damage and the throw of a rotor that a block stops: [Blades](#blades).
- mcs, New: the sound of a helicopter engine has `StallFade` and `QuietBelow` for a rotor that stands: [Sound and dust](#sound-and-dust).
- mcs, New: the layer `detector` has the colours, the thickness and the corners of its frames, and `"Shape": "box"` for a tight frame: [Interfaces](pack-format/interfaces.md).
- mcs, New: a walkthrough for a helicopter, from the model to the screens: [Helicopter](#helicopter).
- mcs, New: `Drive.Class` gives a vehicle the horn of its class, and `Effects.Horn` gives it a different horn: [The horn](#the-horn).
- mcs, New: `Needs` of a key action is a different action that must be on: [The horn](#the-horn).
- mcs, New: `MinDuration` of a key action is the shortest time that a hold stays on: [The horn](#the-horn).
- mcs, New: a helicopter can have two main rotors: coaxial, tandem or side by side: [Two main rotors](#two-main-rotors).
- mcs, New: `Drive.Propellers` of a helicopter can have only `PropStrike`, without `Mounts`: [Blades](#blades).
- mcs, New: `Body.Hull.Crash` sets how a crash breaks a craft. It has the speeds, the parts that break and the blast of the fuel: [A crash](#a-crash).
- mcs, New: `PowerOffControl` of a helicopter is how much of the stick and the pedals works with the engines off: [Helicopter](#helicopter).
- mcs, New: the section of a pack can have a picture or an animation. `banner.py` of the pack kit makes it from a GIF: [The section in the creative tab](#the-section-in-the-creative-tab).
- mcs, New: a click on the picture of a pack can open its page, with `Link` in `Banner`: [The section in the creative tab](#the-section-in-the-creative-tab).
- mcs, New: `"Own": true` in `Tab` gives a pack a separate creative tab, as before: [The section in the creative tab](#the-section-in-the-creative-tab).
- mcs, New: `Order` in `Tab` sets the place of a section in the creative tab: [The section in the creative tab](#the-section-in-the-creative-tab).
- mcs, Fix: the Lancet-51 turns ahead of a moving target after you confirm the dive: [A moving target](#a-moving-target).
- mcs, Breaking: a view does not have the keys "Status" and "Unlinked", because the game shows no message from them. Delete them: [views](pack-format/views.md).
- mcs, Fix: the variable `rth` is true only while the craft returns home. Before, it was also true on a route: [Variables](#how-to-make-a-pack).
- mcs, New: a page for the first pack, with two vehicles that you can load: [Your first pack](#your-first-pack).
- mcs, New: a list of what each version adds and changes for a pack: [Versions of the pack format](#versions-of-the-pack-format).
- mcs, New: `Model.Layers` puts texture layers on a craft, a hand weapon or an object, each with its own condition: [Paints and layers](#paints-and-layers).
- fpvdrones, New: the Molniya-1 drone. You fly it manually with the goggles and the remote of the FPV drone. It starts from the launch ramp and carries a TM-62: [An FPV drone with a wing](#an-fpv-drone-with-a-wing).
- mcs, New: `"Link": {"Guidance": "pilot_only"}` is a craft that only a player flies. It has no route and no autopilot. A wing with it turns at the rates of `Drive.Rates`: [An FPV drone with a wing](#an-fpv-drone-with-a-wing).
- mcs, New: `PilotThrottle` of the function `launch`. The ramp launches such a craft when its motor runs and its throttle is at least this value: [An FPV drone with a wing](#an-fpv-drone-with-a-wing).
- mcs, New: a display in the cockpit is one part in `presets/screens`, and a craft takes it with `From`. Its keys make their mechanisms, their travel and their click (`Cap`), and the display has a `Lamp` and a `Backlight`: [A display in the cockpit](#a-display-in-the-cockpit).
- mcs, New: a page of a screen has the instruments `home_needle` and `home_mark`. It has the readings `home_seconds`, `range` and `page`, and the keys `Wrap`, `Clock` and `Reach`: [A page of a screen](#a-page-of-a-screen).
- mcs, Breaking: the mod has no pages of its own. `pfd`, `nav` and `map` are documents of the Breakline pack. A different pack writes `breakline:pfd`: [A page of a screen](#a-page-of-a-screen).
- mcs, New: a key of a cockpit screen can move a mechanism of its author: `Press` and `PressTo` in `Crew.Screens[].Keys`: [Platforms](pack-format/platforms.md).
- mcs, New: `Twins` in the `Module` of an engine adds more engines on the same shaft. Each one takes damage alone: [Platforms](pack-format/platforms.md).
- mcs, New: the boxes of a collision bone `<name>_strike` strike while the part on the bone `<name>` turns. A player or a mob in them dies. A block in them damages the part: [Blades](#blades).
- mcs, New: `Suspension.Arm` and `Suspension.Strut` of an arm suspension. An arm and a shock absorber move with the wheel: [platforms](pack-format/platforms.md).
- mcs, New: the layer `detector` of an interface puts frames round the crafts in the picture of the camera: [Interfaces](pack-format/interfaces.md).
- mcs, Fix: a propeller in `Drive.Propellers` turns also on a drone with wings. It turns about the `Axis` of its drive, not always about the vertical axis: [An FPV drone with a wing](#an-fpv-drone-with-a-wing).
- mcs, Fix: in each craft with an `Enclosed` seat, no particle shows in the cabin in first person. Dust, smoke and fire stay outside, also with a door open. Before, only the dust of its rotor was hidden, with all doors shut: [Seats](#seats).
- fpvdrones, Fix: the missile of the Uran-9, the Hellfire and the KAB-20L stay in the world on all of their way. Before, they could go out of the sight of their remote operator. Set `World.Far.Enabled` to `false` for such a round: [far policy](pack-format/projectiles.md).
- mcs, New: the key `Drive.Control.DirectSurfaces` with `TrimSpeed`, `SpeedLift`, `Damping`, `GustHold` and the travel of each stick: [Sticks that move the surfaces](#sticks-that-move-the-surfaces).
- mcs, New: a craft can take a present battery or round and change its model or its data, with no new item. Write `{"From": "<id>", ...}` in place of the id: [Change a present part](#change-a-present-part).
- mcs, New: with `From`, an object changes one row of a list by its `Id`: [Rules for a JSON file](#rules-for-a-json-file).
- mcs, New: `Model` of a battery, a round and a mount can hide bones, draw one bone and have texture layers: [Change a present part](#change-a-present-part).
- mcs, New: a device, an interface, a craft and an object can also be a changed part: [Change a present part](#change-a-present-part).
- mcs, New: `Model.Decor` puts a model on the model of a craft or of a part: [Decor](#decor).
- mcs, New: `"Eye": "cockpit"` is a seat whose camera stands at the head of the player, for example a pilot. Worn night vision works there: [Seats](#seats).
- mcs, Fix: two bones for one body part under one seat are an error when the pack loads. This is also true without `Limbs`: [Seats](#seats).
- mcs, Breaking: `Model` of a battery is a block with `File` and `Texture`, and the battery has no key `Texture`: [batteries](pack-format/batteries.md).
- mcs, Breaking: `Model` of a mount is a block with `File` and `Texture`, and the mount has no key `Texture`: [Weapons on a craft](#weapons-on-a-craft).
- mcs, Breaking: `Model` of a round needs `File` and `Texture`. For a round with no model, do not write `Model`: [projectiles](pack-format/projectiles.md).
- mcs, Breaking: `Model` of a device is a block with `File` and `Texture`, and the device has no key `Texture`: [devices](pack-format/devices.md).
- mcs, Breaking: an unknown `Interface` of a camera action stops the load. Before, the game ignored it: [Names in a pack](#names-in-a-pack).
- mcs, Breaking: an unknown `Insert.Hand` or `Preloaded` of an armour and an unknown `Battery` of a group also stop the load: [Names in a pack](#names-in-a-pack).
- mcs, Breaking: a wrong model file of a battery, a round, a mount, a headset or a decor stops the load: [Change a present part](#change-a-present-part).
- mcs, Breaking: a craft has no key `Weapons.Mount`. Write a row of `Model.Decor`: [Decor](#decor).
- fpvdrones, Behaviour: the air carries the Molniya-1. The mouse and the sticks move its surfaces, and the mouse goes back to its centre. The nose follows the flow, and the controls become harder with the speed: [Sticks that move the surfaces](#sticks-that-move-the-surfaces).
- fpvdrones, New: the operator of each drone hears the air. The sound becomes louder with the speed. The cues are `air_rush` and `air_rush_camera`: [The sound of the air](#the-sound-of-the-air).
- fpvdrones, New: the TM-62 has a new model and texture. The model has a different origin. If your pack puts the TM-62 on a vest or a craft, set its `Attach` again: [armor](pack-format/armor.md).
- ragdollquista, New: a page with the format of a skeleton. With one JSON file, a creature of your mod gets a body that falls: [Ragdoll skeletons](#ragdoll-skeletons).
- mcs, New: wind with gusts and thermals. It is off by default: turn it on with `windEnabled` or `/mcs wind enable`. It moves craft, rounds and particles: [Winds](#winds).
- mcs, New: the folder `winds`. One document is one kind of wind: [A wind document](#a-wind-document).
- mcs, New: `Body.Physics.WindScale` gives the share of the wind that a craft feels: [Craft in the wind](#craft-in-the-wind).
- mcs, New: the wind moves rounds. `Motion.Drop.WindScale` gives the share for one round, and the setting `windRounds` turns it off: [Rounds in the wind](#rounds-in-the-wind).
- mcs, New: a gun with a fire control turns its aim against the wind. `MeasuresWind` turns this off: [Rounds in the wind](#rounds-in-the-wind).
- mcs, New: `WindScale` of a particle. The wind then carries it: [Particles in the wind](#particles-in-the-wind).
- fpvdrones, mcsp, breakline, ww2, Value: smoke, dust, fire and spray move with the wind: [Particles in the wind](#particles-in-the-wind).
- mcs, New: the variables `wind_speed`, `wind_angle` and `wind_rise`, for example for [a wind sock](#a-wind-sock).
- mcs, Behaviour: `airspeed` and the IAS of the helicopter display are the speed through the air. With no wind, they do not change: [Conditions and variables](#conditions-and-variables).
- mcs, Behaviour: a wing with its engine off still steers and glides on its route or under its pilot. Before, it was not steered: [A wing with its engine off](#a-wing-with-its-engine-off).
- mcs, New: a wing without `Drive.Propulsion` is a glider. It needs no fuel: [A glider](#a-glider).
- mcs, Fix: `ImpulseScale` in `Blow` of a round also scales the push on a body: [rounds](pack-format/projectiles.md)
- mcs, New: `Ignition` of an engine can be `{"Delay": <seconds>}`. The engine then starts that time after the launch: [A launcher](#a-launcher).
- mcs, New: the event `ignite` of a round. A cue plays when the engine of the round starts: [A launcher](#a-launcher).
- mcs, New: a round can have clips. `Model.Clips` gives the file, and a cue with `flight` or `ignite` plays a clip on the round: [A launcher](#a-launcher).
- mcs, New: `ShowLoaded` of a mount. A hand weapon can show its loaded round, and a craft can hide its rounds: [A launcher](#a-launcher).
- mcs, New: `Motion.Drop.RollRate` is how fast a round turns around its nose: [A launcher](#a-launcher).
- mcs, Fix: the variable `steer` gives the turn of a vehicle on tracks, so its steering wheel turns. Before, it was always 0: [Variables](#conditions-and-variables).
- steelkimiros, New: a pack of armoured vehicles with a full interior. The first one is the BMP-2M: open a hatch or a rear door, then sit down in one of its eight seats. It is a tracked vehicle with a drawn crew that you can copy: [Crafts](#how-to-make-a-craft-a-weapon-or-a-mine).
- mcs, New: `Rules.Warhead.Wave` sets the blast wave of a round: its push, its distance, its speed and its direction: [The blast wave](#the-blast-wave).
- mcs, Behaviour: an explosion throws bodies, items and vehicles by the mass of its explosive and by the blocks around it. A mine below a wheel can turn a vehicle over: [The blast wave](#the-blast-wave).
- ragdollquista, Value: the hips of a humanoid skeleton have more strength to the side (`Abduction` 140): [Skeletons](#ragdoll-skeletons).
- mcs, Behaviour: a round without `ChargeMass` pushes nothing. Before, its `Power` pushed living things. Write `ChargeMass` for each round that explodes: [The blast wave](#the-blast-wave).
- mcs, Behaviour: a charge below the top face of a block pushes a vehicle above it harder. Its fragments go up in a cone: [The blast wave](#the-blast-wave).
- mcs, Behaviour: a vehicle that a strong hit throws turns freely in the air. `Drive.Gear.Upright` helps it again when it is at rest: [Wheels and tracks](#wheels-and-tracks).
- mcs, New: a mine or a charge is an object with the function `charge`. A player puts it down and sets its detonator: [Mines and charges](#mines-and-charges).
- mcs, New: a walkthrough for mines, with a full document for each kind: [Mine or charge](#mine-or-charge).
- mcs, New: `World.Object` of a round lets the item of the round put an object on the ground. The object has a physics body: [An object on the ground](#an-object-on-the-ground).
- mcs, New: the effect `stack` of `Use.Rules` lets a player put a mine on a mine. In the ground the two are one stack: [A mine on a mine](#a-mine-on-a-mine).
- mcs, New: `TriggerDelay` of a charge is the time from its trigger to the explosion. The charge sends the mark `trigger` at the start of this time: [The function `charge`](#the-function-charge).
- mcs, New: `Body.Hull.BlastResistance` decreases the damage of high explosive to a hull: [Mass, armour and health](#mass-armour-and-health).
- mcs, New: `Body.Bury` lets a player bury an object in the ground and clean it with a brush: [Buried objects](#buried-objects).
- mcs, New: the condition of a charge reads the mass, the distance, the side and the lift of a target: [What sets off a charge](#what-sets-off-a-charge).
- mcs, New: a player joins charges with a cord. An explosion sets off near charges, and they explode as one: [Charges that explode together](#charges-that-explode-together).
- mcs, New: a remote of a drone sets off a charge that has a receiver: [Radio charge](#radio-charge).
- mcs, New: `Rules.Warhead.Cluster` makes a round that leaves mines, throws small bombs or lays a line of charges: [A round that throws out things](#a-round-that-throws-out-things).
- mcs, New: `Model.Visibility` hides a small thing until a player looks at its place from near: [Visibility](#visibility).
- mcs, New: `Hold` and `Mark` of a menu row give it a time and a sound: [Places and menus](#places-and-menus).
- mcs, Behaviour: a squad of bots that notices a mine walks round it: [Visibility](#visibility).
- mcs, New: a craft or an object can carry a jammer. `Noise.Shape` `ball` also covers its carrier: [A jammer on a craft](#a-jammer-on-a-craft).
- mcs, Breaking: `jammer` is a name of the engine. A pack cannot declare a variable with this name: [A jammer on a craft](#a-jammer-on-a-craft).
- mcs, Breaking: an unknown key in `Noise` of a device stops the load. Before, the game ignored it: [A jammer on a craft](#a-jammer-on-a-craft).
- mcs, New: `Detector` of a device and `Link.Metal` of an object are the base of a mine detector: [Mine detector](#mine-detector).
- mcs, Behaviour: the ground over a larger charge stops less of its damage. The limit of depth grows with `ChargeMass`: [The blast wave](#the-blast-wave).
- fpvdrones, New: the TM-62 goes on the ground. A wheel or a track sets it off, and it explodes 0.25 seconds after the click of its fuze. A player can bury it, and can put a second one on it. Only a buried one hides: [Mine or charge](#mine-or-charge).
- mcs, New: `Detach.BlastImpulse` breaks a part off a vehicle when an explosion pushes it too hard. The part flies away as a real body: [Parts that come off](#parts-that-come-off).
- mcs, New: a wheel can come off. Its row in `Model.Bones` has `"Motion": "gear"`, `Body` and `Detach`: [Parts that come off](#parts-that-come-off).
- mcs, Behaviour: `Hull.Regeneration` repairs a part that has `Detach` without `Lost`, while the part is on the vehicle. Before, it left out each part with `Detach`: [Parts that come off](#parts-that-come-off).
- fpvdrones, Behaviour: a TM-62 that hangs on a craft or lies as an item explodes from a near explosion: [Charges that explode together](#charges-that-explode-together).
- fpvdrones, New: the PFM-1 petal mine. A step or a lift sets it off: [Mine or charge](#mine-or-charge).
- breakline, New: the M1A2 SEPv2 has a jammer against radio charges. Press J in the seat of the commander or the driver: [A jammer on a craft](#a-jammer-on-a-craft).
- mcs, Fix: when damage destroys a craft that you control from far, you leave it at once. Before, you stayed in the view of the wreck. The key `OnDestroyed` sets what you see: [The document](#the-document-1).

#### New keys

| Document | Key | Value | Description |
|---|---|---|---|
| [pages](pack-format/pages.md) | all keys | | A new document type |
| [presets/classes](pack-format/presets/classes.md) | all keys | | A new document type |
| [presets/screens](pack-format/presets/screens.md) | all keys | | A new document type |
| [winds](pack-format/winds.md) | all keys | | A new document type |
| [armor](pack-format/armor.md) | `Model.Bones[].Detach.Bend` and 5 more | block bend | How an explosion bends the wheel when it does not break it off. Only a wheel (the motion "gear" with Body) uses it. If the key is absent, an explosion does not bend the wheel. |
| [armor](pack-format/armor.md) | `Model.Bones[].Detach.BlastImpulse` and 5 more | number 1..1000000000 | An explosion that gives the part more than this impulse breaks it off, in newton-seconds. The part flies away. A track tears when one of its links gets more than this impulse. If the key is absent, an explosion does not break the part off. |
| [armor](pack-format/armor.md) | `Model.Bones[].Detach.ImpactImpulse` and 5 more | number 1..1000000000 | A blow of another craft that gives the part more than this impulse breaks it off, in newton-seconds. The impulse is the closing speed multiplied by m * M / (m + M). m is the mass of the part, and M is the mass of the other craft. If the key is absent, a blow does not break it off. |
| [armor](pack-format/armor.md) | `Model.Bones[].Detach.MaxThrowSpeed` and 5 more | number 0.1..1000, BLOCKS_PER_SECOND | The greatest speed that an explosion gives the part when it breaks it off. The craft takes the rest of the push. If the key is absent, only the MaxThrowSpeed of the explosion limits it. |
| [armor](pack-format/armor.md) | `Model.Bones[].Frequency` and 5 more | number 0.05..20.0, PER_SECOND | How many strokes the part makes in a second. Only the motion "stroke" uses it. If the key is absent, it is 1. |
| [batteries](pack-format/batteries.md) | `Model.Bone` and 5 more | model bone | The game draws only this bone and its children. The part then has no collision shape from File. If the key is absent, all bones are drawn. |
| [batteries](pack-format/batteries.md) | `Model.Decor` and 6 more | list of decor models | Models that lie on this model, each with its own texture. At most 8. |
| [batteries](pack-format/batteries.md) | `Model.File` and 4 more | string, required | The model file, relative to the pack. |
| [batteries](pack-format/batteries.md) | `Model.HideBones` and 5 more | list of model bone | The game does not draw these bones and their children. The collision shape does not change. |
| [batteries](pack-format/batteries.md) | `Model.Layers` and 5 more | list of block texture layer | Textures that lie on the texture of the model, the first one lowest. Each one shows while its condition is true. At most 8. The conditions read the variables of the craft. |
| [batteries](pack-format/batteries.md) | `Model.Texture` and 4 more | string, required | The texture file, relative to the pack. |
| [cards](pack-format/cards.md) | `Cards[].Done` | condition block | Only for a tip: the condition that is true when the player did what the tip says. Then the tip ends and does not show again. If it is absent, only a click ends the tip. |
| [cues](pack-format/cues.md) | `Particles[].WindScale` and 27 more | number 0.0..2.0 | How much of the wind carries the particle. 1 moves it with the air. 0 does not move it. |
| [cues](pack-format/cues.md) | `Sound.QuietBelow` and 9 more | number 0.0..1.0, SHARE | For the engine of a helicopter: under this share of the full rotor speed, the sound gets quiet. 0 turns this off. |
| [cues](pack-format/cues.md) | `Sound.StallFade` and 9 more | number 0.05..10.0, SECONDS | For the engine of a helicopter: how long the sound takes to die away when a block stops the rotor or the rotor breaks. |
| [devices](pack-format/devices.md) | `Detector` | block detector | The device feels metal near it: the variable "detector". |
| [devices](pack-format/devices.md) | `Noise.Channels` | list of integer 1..8 | The channels that the jammer stops. If the list is empty, it stops all channels. |
| [devices](pack-format/devices.md) | `Noise.HeightOffset` | number -256..256, BLOCKS | The height of the middle of the field above the jammer. |
| [devices](pack-format/devices.md) | `Noise.Major` | number 0..512, BLOCKS | The radius of the ring, to the middle of its tube, or the radius of the ball. |
| [devices](pack-format/devices.md) | `Noise.Minor` | number 0..512, BLOCKS | The radius of the tube of a ring. A ball does not use it. |
| [devices](pack-format/devices.md) | `Noise.Shape` | shape: ring, ball | The form of the field. A ring is clean in its middle, at the jammer. A ball also covers the jammer: the radio is dead in the inner half of its radius. |
| [devices](pack-format/devices.md) | `Noise.VerticalScale` | number 0.01..64 | The height of the field as a multiple of its width. |
| [engines](pack-format/engines.md) | `[Type=diesel].Effects.Sounds.QuietBelow` and 17 more | number 0.0..1.0, SHARE | For the engine of a helicopter: under this share of the full rotor speed, the sound gets quiet. 0 turns this off. |
| [engines](pack-format/engines.md) | `[Type=diesel].Effects.Sounds.StallFade` and 17 more | number 0.05..10.0, SECONDS | For the engine of a helicopter: how long the sound takes to die away when a block stops the rotor or the rotor breaks. |
| [interfaces](pack-format/interfaces.md) | `Layers[][Type=detector].AcquireTime` | number 0..60, SECONDS | The time a craft must be in sight before its frame appears. |
| [interfaces](pack-format/interfaces.md) | `Layers[][Type=detector].Color` | colour #RRGGBB | The colour of the frames. If it is absent, the interface theme gives it. |
| [interfaces](pack-format/interfaces.md) | `Layers[][Type=detector].Corner` | number 0.05..0.5, SHARE | The length of a corner of the frame, as a share of the shorter side. 0.5 is a closed frame. |
| [interfaces](pack-format/interfaces.md) | `Layers[][Type=detector].Margin` | number 1..4 | How much larger than the craft the frame is. |
| [interfaces](pack-format/interfaces.md) | `Layers[][Type=detector].MinSize` | number 0..64, BLOCKS | A craft smaller than this gets no frame. |
| [interfaces](pack-format/interfaces.md) | `Layers[][Type=detector].Outline` | colour #RRGGBB | The colour of the thin edge of the lines. If it is absent, the interface theme gives it. |
| [interfaces](pack-format/interfaces.md) | `Layers[][Type=detector].Range` | number 1..1024, BLOCKS | The largest distance at which a craft gets a frame. |
| [interfaces](pack-format/interfaces.md) | `Layers[][Type=detector].Shape` | shape: square, box | The shape of a frame: square has equal sides, box is as wide and as high as the craft looks in the picture. |
| [interfaces](pack-format/interfaces.md) | `Layers[][Type=detector].Thickness` | number 0.5..8 | Multiplies the thickness of the lines of a frame. |
| [interfaces](pack-format/interfaces.md) | `Layers[][Type=detector].ThirdPerson` | boolean | If true, the layer also shows outside first person. |
| [interfaces](pack-format/interfaces.md) | `Layers[][Type=detector].Window` | boolean | If true, the layer covers the full window, not only the picture of the camera. |
| [mcs-pack](pack-format/mcs-pack.md) | `Tab.Banner` | block Banner | The picture at the top of the section. If it is absent, the section has only its items. |
| [mcs-pack](pack-format/mcs-pack.md) | `Tab.Order` | integer | The position of the section in the tab "MCS". The section with the lowest number is at the top. If it is absent, the section comes after all sections with an Order, in the load order of the packs. |
| [mcs-pack](pack-format/mcs-pack.md) | `Tab.Own` | boolean | If true, the pack has its own creative tab and no section in the tab "MCS". |
| [objects](pack-format/objects.md) | `Body.Bury` | block bury | A player can bury the object. In the ground it has no physics body. An object with mounts, with fire control or with a bone that has a body cannot have it. |
| [objects](pack-format/objects.md) | `Body.Hull.BlastResistance` and 1 more | number 0..1000, KG | The mass of high explosive that does only one half of its damage to the hull, while the parts take the full damage. It works for a round whose "Blast" or "Thermobaric" has an "ArmorClass". 0 is no resistance. A mine with no more than this mass does no damage to the crew. |
| [objects](pack-format/objects.md) | `Body.Hull.Crash` and 1 more | block crash | How a crash breaks the hull. If the key is absent, one contact takes 100 health at most. |
| [objects](pack-format/objects.md) | `Link.Metal` | number 0.0..1.0, SHARE | How much metal a detector feels in the object, from 0 (none) to 1. |
| [objects](pack-format/objects.md) | `Model.Layers` and 1 more | list of texture layers | Textures that lie on the texture of the model, the first one lowest. Each one shows while its condition is true. At most 8. |
| [objects](pack-format/objects.md) | `Model.Visibility` and 1 more | block visibility | How near a player must be to notice the object. If the key is absent, the object is always drawn. |
| [objects](pack-format/objects.md) | `Use.Functions[][Type=charge].ArmingDelay` | number 0..600, rounded to a tick (1/20), SECONDS | The time from the set fuze, or from the placement, to the armed charge. |
| [objects](pack-format/objects.md) | `Use.Functions[][Type=charge].Cord` | block cord | A player can join the charge to a second one. If the key is absent, he cannot. |
| [objects](pack-format/objects.md) | `Use.Functions[][Type=charge].Fuze` | block fuze of a charge | The part that a player sets and takes out. If the key is absent, the charge always has its fuze. |
| [objects](pack-format/objects.md) | `Use.Functions[][Type=charge].Round` | projectile id or a block with From, required | The round that explodes. Its item is the item of the object, if the object has none. |
| [objects](pack-format/objects.md) | `Use.Functions[][Type=charge].SelfDestruct` | block self-destruct | The end of an armed charge after a time. If the key is absent, it stays. |
| [objects](pack-format/objects.md) | `Use.Functions[][Type=charge].Sense` | block sense | The charge feels what comes near. If the key is absent, it feels only what touches it. |
| [objects](pack-format/objects.md) | `Use.Functions[][Type=charge].TriggerDelay` | number 0..60, rounded to a tick (1/20), SECONDS | The time from the moment that the condition, a signal or the self-destruction sets the charge off to the explosion. At its start the object sends the mark "trigger" to its cues, and the removal of the fuze stops it. A destroyed charge, or one that a different explosion sets off, does not wait. |
| [objects](pack-format/objects.md) | `Use.Functions[][Type=charge].When` | condition | The armed charge explodes when this condition is true. If the key is absent, only a signal, a blow or an explosion sets it off. |
| [objects](pack-format/objects.md) | `Use.Functions[][Type=launch].PilotThrottle` | number 0.0..1.0 | The launch starts when the motor runs and the throttle of the pilot is at this value or above, 0 to 1. Only a craft with the Guidance "pilot_only" uses it. |
| [objects](pack-format/objects.md) | `Use.InteractZones[].Home` and 1 more | boolean | If it is true, the place stays where its part belongs, also while the part is off, bent or torn. The part needs no model there. If it is false, the place moves with the part and goes away with it. |
| [objects](pack-format/objects.md) | `Weapons.FireControl.MeasuresWind` | boolean | If true, the computer measures the wind at the gun and turns the aim against the drift. |
| [objects](pack-format/objects.md) | `Weapons.Mounts[].ShowLoaded` and 1 more | boolean | If true, a loaded point draws the model of its round at its Attach. If it is absent, a craft draws it and a hand weapon does not. |
| [particles](pack-format/particles.md) | `WindScale` | number 0.0..2.0 | How much of the wind carries the particle. 1 moves it with the air. 0 does not move it. |
| [platforms](pack-format/platforms.md) | `Body.Physics.WindScale` | number 0.0..2.0 | How much of the wind the craft feels. 1 is the real wind. 0 is no wind. |
| [platforms](pack-format/platforms.md) | `Crew.Screens[].Backlight` | block screen backlight | For a page: the light behind the keys. If it is absent, there is none. |
| [platforms](pack-format/platforms.md) | `Crew.Screens[].Cap` | block key cap | For a page: the Cap of each key that has no Cap and no Press of its own. |
| [platforms](pack-format/platforms.md) | `Crew.Screens[].Lamp` | block screen lamp | For a page: the light that the picture gives. If it is absent, there is none. |
| [platforms](pack-format/platforms.md) | `Drive.Class` | string | The class of the vehicle, a file in presets/classes. It gives the craft its horn. If the key is absent, the craft has no class. |
| [platforms](pack-format/platforms.md) | `Drive.Control.DirectSurfaces` | block direct surfaces | The sticks move the control surfaces of a wing, and no stabiliser holds it. If the key is absent, a stabiliser holds the wing. |
| [platforms](pack-format/platforms.md) | `Drive.Control.Helicopter.CruisePitch` | number 1..80, DEGREES | The largest nose-down pitch near MaxSpeed. At a low speed it is MaxPitch. A value above MaxPitch has no effect. |
| [platforms](pack-format/platforms.md) | `Drive.Control.Helicopter.HoverAssist` | number 0..1 | How strongly the craft stops by itself at a low speed when the player lets go of the stick. 0 turns this off. |
| [platforms](pack-format/platforms.md) | `Drive.Control.Helicopter.PowerOffControl` | number 0..1, SHARE | How much of the stick and the pedals works in the air while no engine turns the rotor. It gets smaller as the rotor slows. 1 is full control while the rotor turns. |
| [platforms](pack-format/platforms.md) | `Drive.Control.Helicopter.PowerOffFade` | number 0.001..60, SECONDS | How slowly the controls become weak when the engines stop, and strong again after a start. |
| [platforms](pack-format/platforms.md) | `Drive.Control.Helicopter.RotorDifference` | number 0..1, SHARE | For two main rotors: how far the blade angles of the two can go apart, as a part of the travel of the lever. A coaxial helicopter turns its nose with it, and a tandem one moves its nose down and up. |
| [platforms](pack-format/platforms.md) | `Drive.Gear.Wheels[].Suspension.Arm` | model bone | A bone that turns with the arm. Only the arm style takes it. |
| [platforms](pack-format/platforms.md) | `Drive.Gear.Wheels[].Suspension.Strut` | block strut | A leg that stays on the arm and points at the hull. Only the arm style takes it. |
| [platforms](pack-format/platforms.md) | `Drive.Propellers.PropStrike.CraftDamage` | number 0..100 | Multiplies the damage of the turning blades to a different craft. At 1 it is as much as the blades lose. |
| [platforms](pack-format/platforms.md) | `Drive.Propellers.PropStrike.CutsFrom` | number 0..1, SHARE | The share of the full speed above which turning blades kill a player or a mob, and a block damages them. |
| [platforms](pack-format/platforms.md) | `Drive.Propellers.PropStrike.FullMass` | number 0.001..100000, KG | A craft of this mass or more damages the blades fully. A lighter craft damages them less. |
| [platforms](pack-format/platforms.md) | `Drive.Propellers.PropStrike.StopDamage` | number 0..1, SHARE | The share of its health that a rotor loses when a block stops its solid blades at full speed. At a lower speed, it loses less. |
| [platforms](pack-format/platforms.md) | `Drive.Propellers.PropStrike.StopPush` | number 0..1, SHARE | How much of the momentum of the rotor throws the craft when a block stops its solid blades. 0 is no throw. |
| [platforms](pack-format/platforms.md) | `Drive.Propulsion.Units[].Drives[][Type=propeller].GroundEffect` and 1 more | number 0..2 | How strongly the air between a rotor and the ground slows a descent. 1 is a real rotor. It needs Collective and Cyclic. |
| [platforms](pack-format/platforms.md) | `Drive.Propulsion.Units[].Ignition.Delay` and 1 more | number 0..30, SECONDS | The time from the launch to the start of the engine. |
| [platforms](pack-format/platforms.md) | `Drive.Propulsion.Units[].Module.Twins` and 1 more | list of string | The groups of more engines on the same shaft, for example the second engine of a helicopter. Each engine has its own Health and gives an equal part of the power. |
| [platforms](pack-format/platforms.md) | `Effects.Horn` | string | The cue of the horn, a file in cues. If the key is absent, it is the horn of Drive.Class. An empty text is a craft without a horn. |
| [platforms](pack-format/platforms.md) | `Link.Signal.Interference` | interference: analog, digital, none | How the picture breaks when the signal is weak: analog (snow), digital (blocks) or none. The default is digital with CleanFeed and analog without it. |
| [platforms](pack-format/platforms.md) | `Link.Signal.InterferenceStrength` | number 0.0..4.0 | How strong the interference of the picture is. It does not change the link. |
| [platforms](pack-format/platforms.md) | `Use.Actions[].MinDuration` | number 0.0..10.0, SECONDS | For Press hold: the shortest time that the state is on, also after a quick press. |
| [platforms](pack-format/platforms.md) | `Use.Actions[].Needs` | string | The id of a different key action. This key does nothing while that action is off. An example is a horn that works only with the view from the cab. |
| [platforms](pack-format/platforms.md) | `Weapons.FireControl[].MeasuresWind` | boolean | If true, the computer measures the wind at the gun and turns the aim against the drift. |
| [presets/mounts](pack-format/presets/mounts.md) | `ShowLoaded` | boolean | If true, a loaded point draws the model of its round at its Attach. If it is absent, a craft draws it and a hand weapon does not. |
| [presets/parts](pack-format/presets/parts.md) | `Screen.Backlight` and 2 more | block screen backlight | For a page: the light behind the keys. If it is absent, there is none. |
| [presets/parts](pack-format/presets/parts.md) | `Screen.Boot.Duration` and 3 more | number 0.01..3600, SECONDS | How long the screen starts. A mechanism of the craft that Power names has its own time. |
| [presets/parts](pack-format/presets/parts.md) | `Screen.Cap` and 2 more | block key cap | For a page: the Cap of each key that has no Cap and no Press of its own. |
| [presets/parts](pack-format/presets/parts.md) | `Screen.Keys[].Cap` and 3 more | block key cap | The part of the model that a press moves. If it is absent, the Cap of the screen applies. With neither, no part moves. |
| [presets/parts](pack-format/presets/parts.md) | `Screen.Keys[].Legend.Pages` and 3 more | list of string | The pages on which the text shows. If it is empty, the text shows on all pages. |
| [presets/parts](pack-format/presets/parts.md) | `Screen.Keys[].Press` and 3 more | string | A mechanism of the craft that a press moves in place of a Cap. If it is empty, the key has its Cap. |
| [presets/parts](pack-format/presets/parts.md) | `Screen.Keys[].PressTo` and 3 more | string | The state that a press sets on the mechanism of Press. A trigger of that mechanism moves the part back. |
| [presets/parts](pack-format/presets/parts.md) | `Screen.Lamp` and 2 more | block screen lamp | For a page: the light that the picture gives. If it is absent, there is none. |
| [presets/rows](pack-format/presets/rows.md) | `Rows[].Cues` and 2 more | block Row cues | What the row plays at each step: a cue id, a cue or a list. A cue with no Bone plays at the place of the zone. A row on an item in a slot plays nothing. |
| [presets/rows](pack-format/presets/rows.md) | `Rows[].From` and 2 more | string | The id of a preset that has one row. Each key that you write replaces the key of that row, and null removes it. In Cues, this is true for each step. To take all rows of a preset, write only its id in Rows. |
| [presets/rows](pack-format/presets/rows.md) | `Rows[].Hand` and 2 more | platform id | The id of the hand platform that the player has in the hands while the player holds the row. All players see it. The row must have Hold. A row on an item in a slot does not use it. |
| [presets/rows](pack-format/presets/rows.md) | `Rows[].Hold` and 2 more | number 0.0..60.0, SECONDS | The time that the player holds the interact key and looks at the place. Then the row runs. 0 runs it on one press. A row on an item in a slot does not wait. |
| [presets/rows](pack-format/presets/rows.md) | `Rows[].Mark` and 2 more | string | A name. When the row starts, the cues with "On": "mark" and this name play for the players who see the carrier. |
| [projectiles](pack-format/projectiles.md) | `Model.Clips` | string | The animation file of the clips that have only "#name". |
| [projectiles](pack-format/projectiles.md) | `Motion.Drop.RollRate` | number 0..3600, DEGREES_PER_SECOND | How fast the model turns around its nose. AxialRoll must be true. |
| [projectiles](pack-format/projectiles.md) | `Motion.Drop.WindScale` | number 0.0..2.0 | How much of the wind moves the round. 1 is the real wind. 0 is no wind. |
| [projectiles](pack-format/projectiles.md) | `Rules.Fuze.Chain` | block chain fuze | An explosion near the round explodes it. If it is absent, an explosion does not explode the round. |
| [projectiles](pack-format/projectiles.md) | `Rules.Warhead.Cluster` | block cluster | The round throws out children, for example mines or small bombs. |
| [projectiles](pack-format/projectiles.md) | `Rules.Warhead.Wave` | block wave | How the wave of ChargeMass throws bodies, entities and vehicles. If it is absent, each default of the block applies. |
| [projectiles](pack-format/projectiles.md) | `World.Object` | object id or a block with From | The object that a player puts on the ground with the item of the round, for example a mine. If it is absent, the item puts down no object. |
| [propulsors](pack-format/propulsors.md) | `[Type=propeller].GroundEffect` | number 0..2 | How strongly the air between a rotor and the ground slows a descent. 1 is a real rotor. It needs Collective and Cyclic. |

#### Removed keys

| Document | Key | Replacement |
|---|---|---|
| [batteries](pack-format/batteries.md) | `Texture` and 2 more | use Model.Texture |
| [objects](pack-format/objects.md) | `Weapons.Mounts[].Texture` and 1 more | use Model.Texture |
| [platforms](pack-format/platforms.md) | `Weapons.Mount` | use Model.Decor |
| [views](pack-format/views.md) | `Status` | delete this key, because the game shows no message from it |
| [views](pack-format/views.md) | `Unlinked` | delete this key, because the game shows no message from it |

#### Keys with a different value or default

| Document | Key | Before | Now |
|---|---|---|---|
| [armor](pack-format/armor.md) | `General.DropsAs` and 20 more | pack id | platform id or a block with From |
| [armor](pack-format/armor.md) | `Model.Bones[].Bone` and 5 more | model bone | model bone or a list of them |
| [armor](pack-format/armor.md) | `Model.Bones[].Detach.With` and 5 more | list of string | list of model bone |
| [armor](pack-format/armor.md) | `Protection.Insert.Hand` | string | platform id or a block with From |
| [armor](pack-format/armor.md) | `Wear.Preloaded` | string | projectile id |
| [armor](pack-format/armor.md) | `Wear.Projectiles` | list of block projectile row | list of block round row |
| [armor](pack-format/armor.md) | `Wear.Projectiles[].Id` | string | projectile id or a block with From |
| [batteries](pack-format/batteries.md) | `Model` | string | block part model |
| [devices](pack-format/devices.md) | `Model` and 1 more | string | block part model |
| [devices](pack-format/devices.md) | `Noise` | block Noise | block jammer |
| [interfaces](pack-format/interfaces.md) | `Layers` | list of Type: airframe, anvis, boot, cells, cyclic, gunner, keys, no_signal, pod, rounds, sticks, tracks, vector, or the id of an add-on | list of Type: airframe, anvis, boot, cells, cyclic, detector, gunner, keys, no_signal, pod, rounds, sticks, tracks, vector, or the id of an add-on |
| [mcs-pack](pack-format/mcs-pack.md) | `Tab.Icon` | default required | default absent |
| [mcs-pack](pack-format/mcs-pack.md) | `Tab.Title` | default required | default absent |
| [objects](pack-format/objects.md) | `Crew.Camera.Interface` and 3 more | interface id | interface id or a block with From |
| [objects](pack-format/objects.md) | `Crew.Devices[].Device` and 1 more | device id | device id or a block with From |
| [objects](pack-format/objects.md) | `Crew.Seats[].Eye` and 1 more | craft, own, head | craft, own, head, cockpit |
| [objects](pack-format/objects.md) | `Crew.Seats[].OnDestroyed` and 1 more | eject, kill | eject, kill, fall |
| [objects](pack-format/objects.md) | `Use.Functions` | list of Type: launch, or the id of an add-on | list of Type: launch, charge, or the id of an add-on |
| [objects](pack-format/objects.md) | `Use.InteractZones[].Bone` and 1 more | string | string or a list of them |
| [objects](pack-format/objects.md) | `Weapons.Mounts[].Device` and 1 more | device id | device id or a block with From |
| [objects](pack-format/objects.md) | `Weapons.Mounts[].Model` and 1 more | string | block part model |
| [objects](pack-format/objects.md) | `Weapons.Mounts[].Points[].Projectile` and 1 more | projectile id | projectile id or a block with From |
| [objects](pack-format/objects.md) | `Weapons.Mounts[].Projectile` and 1 more | projectile id or a list of them | projectile id or a block with From, or a list of them |
| [platforms](pack-format/platforms.md) | `Drive.Batteries` | list of battery rows | list of block battery row |
| [platforms](pack-format/platforms.md) | `Drive.Batteries[].Id` | string | battery id or a block with From |
| [platforms](pack-format/platforms.md) | `Drive.Flight.Warhead` | round id, or an inline warhead block | round id, a block with From, or an inline warhead block |
| [platforms](pack-format/platforms.md) | `Drive.Propellers.Mounts` | default required | default absent |
| [platforms](pack-format/platforms.md) | `Drive.Propulsion.Units[].Ignition` and 1 more | "switch", "launch" or a block with When | "switch", "launch" or a block with When or Delay |
| [platforms](pack-format/platforms.md) | `Drive.Propulsion.Units[].Ignition.When` and 1 more | default required | default absent |
| [platforms](pack-format/platforms.md) | `Link.Guidance` | autonomous, waypoint or pilotable | autonomous, waypoint, pilotable or pilot_only |
| [platforms](pack-format/platforms.md) | `Link.Receivers[].Device` | device id | device id or a block with From |
| [presets/groups](pack-format/presets/groups.md) | `Units[].Battery` | string | battery id |
| [presets/groups](pack-format/presets/groups.md) | `Units[].Object` | object id | object id or a block with From |
| [presets/groups](pack-format/presets/groups.md) | `Units[].Platform` | platform id | platform id or a block with From |
| [presets/mounts](pack-format/presets/mounts.md) | `Device` | device id | device id or a block with From |
| [presets/mounts](pack-format/presets/mounts.md) | `Projectile` | projectile id or a list of them | projectile id or a block with From, or a list of them |
| [projectiles](pack-format/projectiles.md) | `Model` | block projectile model, default {} | block round model, default absent |
| [projectiles](pack-format/projectiles.md) | `Model.File` | default "" | default required |
| [projectiles](pack-format/projectiles.md) | `Model.Texture` | default "" | default required |

### 1.0.0-beta.29 (2026-12-23)

- mcs, Breaking: the pack format is new. The keys are in blocks (`General`, `Model`, `Body`, `Drive` and others), and many have a new name.
  A pack for an older version does not load. The error message of an old key gives the new key: [the document](#the-document-1).
- mcs, New: a reference with each key, its unit, its default and its description, and a schema for an editor: [pack-format](pack-format).
- mcs, New: `From` starts a document as a copy of a different one, and `Template` makes a parent: [Rules for a JSON file](#rules-for-a-json-file).
- mcs, New: a patch changes a document of a different pack: [patches](#how-to-change-a-document-of-a-different-pack).
- mcs, New: a text is a string or a map of languages in the JSON. `/mcs pack lang` writes a file for a translator: [Texts](#texts).
- mcs, New: `/mcs pack reload` reads the documents again in a world: [Load, test and correct](#load-test-and-correct).
- mcs, New: the game checks each name that a pack uses, and an error gives the nearest correct name: [Names in a pack](#names-in-a-pack).
- mcs, New: `Blast.ArmorClass` and `Thermobaric.ArmorClass` give the armour that a near blast can damage: [projectiles](pack-format/projectiles.md).
- mcs, New: `Drive.Forces` adds a force that an add-on makes to a craft: [platforms](pack-format/platforms.md).
- mcs, New: `Addon` in `mcs-pack.json` names the Java class that starts an add-on: [mcs-pack](pack-format/mcs-pack.md).
- mcs, New: a ground craft on a route goes round walls, high steps and deep water. `Climb`, `Wade` and `HalfWidth` of `Drive.Gear.Drivetrain` set the limits: [platforms](pack-format/platforms.md).
- mcs, New: `"Engage": "hostile"` lets a gun fire at enemies and hostile mobs without an order: [platforms](pack-format/platforms.md).
- mcs, New: `Pouch` and `Lamp` of a squad member, and `HoldRadius` of `Behavior`: [squads](pack-format/squads.md).
- mcs, Behaviour: an unknown key or a wrong value stops the game, and the console lists each error: [Load, test and correct](#load-test-and-correct).
- mcs, Behaviour: a craft with a warhead of its own goes off when any of its parts hits a target fast enough. The hit also does the `ContactDamage` of the warhead: [projectiles](pack-format/projectiles.md).
- mcs, Behaviour: the vanilla team of an entity is its side, before the `Side` of its squad. A squad does not fire at an ally: [squads](pack-format/squads.md).
