# views

## $: view

One way to see a craft.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Priority | integer 0..1000 | NONE | 100 | The game tries the view with the lowest number first. |
| Carry | carry: ride, head, hand, session, seat, seat_own, platform_hand or <mod>:<id> | NONE | "" | How the player holds the device, or where the player sits. If it is empty, the view needs none. |
| Device | device id | NONE | "" | The id of the device that the view needs. If it is empty, the view needs no device. |
| Subject | subject: session, ride, link, self | NONE | "" | The craft that the view shows: of the open session, of the seat (ride), of the device (link), or in the hands (self). If it is empty, there is none. |
| SubjectFallback | subject: session, ride, link, self | NONE | "" | The subject that applies when Subject finds no craft. |
| RequiresSignal | boolean | NONE | false | If true, the view needs a radio link. |
| Traits | block view traits | NONE | {} | What the view changes for the player. |

## $.Traits: view traits

What the view changes for the player.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| HidesOperatorModel | boolean | NONE | false | If true, the player model of Minecraft is not drawn. |
| ShowsOperatorBody | boolean | NONE | false | If true, the picture shows the body of the player at its real position. |
| HidesHeldItem | boolean | NONE | false | If true, the hand and the held item are not drawn in first person. |
| HidesVanillaHud | boolean | NONE | false | If true, the hotbar, the crosshair and the overlay of Minecraft are hidden. |
| BlocksVanillaMovement | boolean | NONE | false | If true, the movement keys do not move the player. |
| VideoFeed | boolean | NONE | false | If true, the picture comes from the camera of the craft. |
| DrawsInterface | boolean | NONE | false | If true, the interface of the craft shows over the view. |
| NearPlane | number 0.001..1.0 | BLOCKS | 0.05 | The distance from the camera at which the picture starts. |
| HidesCrosshair | boolean | NONE | false | If true, only the crosshair of Minecraft is hidden. |

## Removed keys

- $.Status: delete this key, because the game shows no message from it
- $.Unlinked: delete this key, because the game shows no message from it
- $.StatusKey: delete this key, because the game shows no message from it
- $.UnlinkedKey: delete this key, because the game shows no message from it
- $.Traits.DrawsOsd: use DrawsInterface
