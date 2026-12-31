# gearboxes

## $: gearbox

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

## $.Converter: Converter

A torque converter between the engine and the gearbox.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| StallRatio | number 1..10 | NONE | required | Multiplies the torque of the engine when the craft does not move. |
| CouplingRatio | number 0.05..1 | NONE | 0.85 | At this part of the engine speed, the converter stops multiplying the torque. |

## $.LowRange: LowRange

The low gears of an all-wheel-drive vehicle, for slow movement with much force.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Ratio | number 1..10 | NONE | required | Multiplies the torque in low range. |
| EngageSpeed | number 0..50 | BLOCKS_PER_SECOND | 1.0 | Low range starts only below this speed and in first gear. |
| EngageTime | number 0..60 | SECONDS | 0.5 | How long the player must hold the throttle at KickDown before low range starts. |

## $.Gate: gate

The positions of the gear lever as [side, fore]. Side -1 is left for the driver, fore 1 is forward, and fore 0 is the neutral row.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| From | string | NONE | absent | The preset to start from, a file in presets/gates. The other keys here replace its keys. |
| Slots | map of list of number | NONE | required | The position for each gear: R reverse, N neutral (necessary), 1 and higher forward gears, D all forward gears without a position. |

## Removed keys

- $.Id: use From
