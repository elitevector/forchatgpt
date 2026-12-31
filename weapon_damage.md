# weapon_damage

## $: damage profile

The damage of a round from a different mod.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Match | block damage match | NONE | {} | The hits to which the profile applies. |
| Formula | formula: flat or velocity | NONE | "flat" | flat: each hit has the damage of Damage. velocity: the damage of the round is multiplied by Coefficient. |
| Damage | number | NONE | 0.0 | The damage of each hit. Only for flat. |
| Coefficient | number | NONE | 0.0 | The factor for the damage of the round. Only for velocity. |

## $.Match: damage match

The hits to which a damage profile applies.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Diameter | number 0.0..10000.0 | MILLIMETRES | 0.0 | The calibre of the round. 0 is for all calibres. |
| ProximityFuze | boolean | NONE | false | If true, the profile applies only to rounds with a proximity fuze. |

## Removed keys

- $.Match.HasProximityFuze: use ProximityFuze
