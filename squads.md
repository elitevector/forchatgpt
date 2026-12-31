# squads

## $: squad

A squad: its side, its members and how they fight.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Side | string | NONE | "squad" | The side of the squad. The members of a different side are opponents. |
| HostileToPlayers | boolean | NONE | true | If true, players in Survival mode and Adventure mode are opponents. |
| Members | list of block squad member | NONE | [] | The types of members in the squad. |
| Behavior | block squad behavior | NONE | {} | How the squad fights. |

## $.Members[]: squad member

One type of member. Count members of it join the squad.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Weapon | string | NONE | required | The item id of the weapon. |
| Skin | string | NONE | "minecraft:textures/entity/player/wide/steve.png" | The texture of the body. |
| Health | number 1.0..1024.0 | NONE | 20.0 | The health of the member. |
| Count | integer 1..32 | NONE | 1 | The number of members of this type. |
| AimError | number 0..45 | DEGREES | 1.5 | The error of the aim. |
| Reaction | number 0..10, rounded to a tick (1/20) | SECONDS | 0.4 | The time before the member fires at a new opponent. |
| SpeedScale | number 0.1..4 | NONE | 1.0 | The walk speed, as a factor of the standard speed. |
| Pouch | integer -1..100000 | NONE | -1 | The number of spare rounds. -1 has no limit. |
| Lamp | lamp: off, on, night | NONE | "off" | When the lamp of the weapon is on. night is only while the sky is dark. |

## $.Behavior: squad behavior

How a squad sees, hears, takes cover, works together and searches.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| SightRange | number 1..512 | BLOCKS | 64.0 | The largest distance at which a member sees an opponent. |
| HearRange | number 1..1024 | BLOCKS | 96.0 | The largest distance at which a member hears a shot. |
| CoverRadius | number 3..48 | BLOCKS | 12.0 | The radius in which a member looks for cover. |
| CoverSamples | integer 1..512 | NONE | 48 | The number of places that a member examines for cover. |
| SuppressPerPass | number 0..1 | NONE | 0.35 | How much suppression a round adds when it passes very near. A round that passes farther away adds less. |
| SuppressDecay | number 0..10 | PER_SECOND | 0.25 | How quickly a member loses its suppression. |
| FleeHealthShare | number 0..1 | NONE | 0.35 | A member flees when its share of health is below this value. |
| Regroup | number 1..256 | BLOCKS | 20.0 | The distance from the centre of the squad at which a member goes back to the squad. |
| BoundTimeout | number 0..60, rounded to a tick (1/20) | SECONDS | 2.0 | How long a member waits for covering fire before it moves. |
| Overwatch | number 0.05..60, rounded to a tick (1/20) | SECONDS | 2.5 | How long one member covers the movement of a different member. |
| FixMinBearings | integer 2..16 | NONE | 2 | The number of bearings that are necessary to find the position of an opponent. |
| FixMinSpread | number 0..90 | DEGREES | 15.0 | The smallest angle between these bearings. |
| Bearing | number 0.05..120, rounded to a tick (1/20) | SECONDS | 4.0 | How long a bearing to a sound stays in use. |
| CallDelay | number 0..10, rounded to a tick (1/20) | SECONDS | 0.3 | The delay before a different member hears a call. |
| Stickiness | number 0..1 | NONE | 0.15 | How much better the score of a new action must be to replace the current action. |
| HoldDuration | number 0..60, rounded to a tick (1/20) | SECONDS | 1.0 | The shortest time for which a member keeps an action. |
| Search | number 0..600 | SECONDS | 45.0 | How long the squad looks for an opponent that it lost. |
| AdvanceStep | number 1..48 | BLOCKS | 6.0 | The length of one step of the advance. |
| Suppress | number 0..60 | SECONDS | 8.0 | How long after the last contact a member fires at the position of a hidden opponent. |
| SuppressRadius | number 0.5..24 | BLOCKS | 4.0 | A member fires at a hidden opponent only if its position is known within this radius. |
| SuppressPause | number 0..10, rounded to a tick (1/20) | SECONDS | 1.2 | The shortest pause between two bursts at a hidden opponent. |
| ReturnFire | number 0..10, rounded to a tick (1/20) | SECONDS | 2.0 | How long a member fires back after a shot at it. |
| ReadyReactionShare | number 0..1 | NONE | 0.5 | The share of Reaction that a member needs when it already aims at the opponent. |
| HoldRadius | number 0.5..64 | BLOCKS | 4.0 | The radius of a hold order that names no radius. |

## Removed keys

- $.Members[].AimErrorDeg: use AimError
- $.Members[].ReactionTicks: use Reaction
- $.Members[].Speed: use SpeedScale
- $.Behavior.SightRangeM: use SightRange
- $.Behavior.HearRangeM: use HearRange
- $.Behavior.CoverRadiusM: use CoverRadius
- $.Behavior.SuppressDecayPerS: use SuppressDecay
- $.Behavior.RegroupM: use Regroup
- $.Behavior.BoundTimeoutTicks: use BoundTimeout
- $.Behavior.OverwatchTicks: use Overwatch
- $.Behavior.FixMinSpreadDeg: use FixMinSpread
- $.Behavior.BearingTicks: use Bearing
- $.Behavior.CallDelayTicks: use CallDelay
- $.Behavior.HoldTicks: use HoldDuration
- $.Behavior.SearchSeconds: use Search
- $.Behavior.AdvanceStepM: use AdvanceStep
- $.Behavior.SuppressSeconds: use Suppress
- $.Behavior.SuppressRadiusM: use SuppressRadius
- $.Behavior.SuppressPauseTicks: use SuppressPause
- $.Behavior.ReturnFireTicks: use ReturnFire
