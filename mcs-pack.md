# mcs-pack

## $: mcs-pack

The identity of the pack and its load order.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | required | The mod id of the pack. |
| Name | string | NONE | absent | The name of the pack. If it is absent, the name of the mod applies. |
| After | list of string | NONE | [] | The ids of the packs that load before this pack. |
| Tab | block Tab | NONE | absent | The section of the pack in the creative tab "MCS". If it is absent, the pack has no section. |
| Defaults | block Defaults | NONE | absent | The ids that apply when an item or a document names none. |
| EntityMass | map of number | KG | {} | The mass of each entity type, by entity type id. A type that is not in the list gets its mass from its size. |
| Frightened | map of block Frightened | NONE | {} | The entity types that run away from a craft, by entity type id. |
| Addon | string | NONE | absent | The Java class that starts the add-on. It implements McsAddon. |

## $.Tab: Tab

The section of the pack in the creative tab "MCS".

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Title | text string or language map | NONE | absent | The title of the tab, if the pack has its own tab. If it is absent, the Name of the pack applies. The tab "MCS" does not show it. |
| Icon | string | NONE | absent | The item that is the icon of the tab, if the pack has its own tab. The tab "MCS" has the icon of its first section. If it is absent, the first item of the pack applies. |
| Own | boolean | NONE | false | If true, the pack has its own creative tab and no section in the tab "MCS". |
| Order | integer | NONE | absent | The position of the section in the tab "MCS". The section with the lowest number is at the top. If it is absent, the section comes after all sections with an Order, in the load order of the packs. |
| Banner | block Banner | NONE | absent | The picture at the top of the section. If it is absent, the section has only its items. |

## $.Tab.Banner: Banner

The picture of the section of the pack.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Texture | string | NONE | required | The PNG file of the picture. The width is 160 px. The height of each frame is 16, 34 or 52 px, for 1, 2 or 3 rows. The frames are one below the other. More columns are possible: down the first column, then the next column to the right. A larger file has a whole multiple of the width and of the height. The maximum width and height of the file are 8192 px. Draw the name of the pack in the picture, because the game does not write it. |
| Frames | integer 1..512 | NONE | 1 | The number of frames in the file. If it is absent, the picture does not move. |
| FrameRate | number 0.1..60.0 | PER_SECOND | 20.0 | The number of frames that the animation shows in one second. |
| Link | string | NONE | absent | The https address that a click on the picture opens. The game shows the address and asks the player first. If it is absent, a click does nothing. |

## $.Defaults: Defaults

The ids that apply when an item or a document names none.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| View | string | NONE | absent | The id of the default view. |
| Remote | string | NONE | absent | The device id of the default remote. |
| Goggles | string | NONE | absent | The device id of the default goggles. |
| Controller | string | NONE | absent | The device id of the default controller. |
| Receiver | string | NONE | absent | The device id of the default receiver. |

## $.Frightened{}: Frightened

How an entity type runs away from a craft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Range | number | BLOCKS | 24.0 | The distance from a craft at which the entity starts to run. |
| SpeedScale | number | NONE | 1.0 | The speed of the run, as a factor of the walk speed. |
| Bell | boolean | NONE | false | If true, the entity rings a bell that is near while it runs. |

## Removed keys

- $.Defaults.Platform: set "General": {"Default": true} in the default document
- $.Defaults.Ammo: set "General": {"Default": true} in the default document
- $.Defaults.Battery: set "General": {"Default": true} in the default document
- $.Defaults.Object: set "General": {"Default": true} in the default document
- $.Defaults.Sight: set Camera.Interface in each platform, because a pack has no default
- $.Defaults.Armor: set "General": {"Default": true} in the default document
- $.Frightened{}.Speed: use SpeedScale
