# thermal

## $: thermal table

What a heat camera sees: groups of blocks, the heat of entities and dead bodies.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Bodies | list of string | NONE | absent | The entity type ids of dead bodies. A dead body is hot at first and then becomes cold. |
| Entities | block entity heat | NONE | absent | The heat of entities. It replaces the values of the earlier files. |
| Groups | list of block thermal group | NONE | [] | The groups of blocks. If a block is in more than one group, the last group applies. Required when Bodies and Entities are absent. |

## $.Entities: entity heat

How entities look in a heat picture. If a key is absent, the value of the earlier file stays.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Hot | number 0.0..1.0 | NONE | absent | The temperature of a living body and of a warm craft. 1 is the hottest. |
| CraftWarm | number | SECONDS | absent | How long a craft takes to become warm with its engine on. It must be above 0. |
| CraftCool | number | SECONDS | absent | How long a craft takes to become cold with its engine off. It must be above 0. |
| BodyCoolMin | number | SECONDS | absent | The shortest time in which a dead body becomes cold. It must be above 0. |
| BodyCoolMax | number | SECONDS | absent | The longest time in which a dead body becomes cold. Each body has its own time. It must not be less than BodyCoolMin. |

## $.Groups[]: thermal group

The heat properties of a set of blocks.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Id | string | NONE | "" | The name of the group in error messages. |
| Temperature | number 0.0..1.0 | NONE | required | The temperature that the sensor reads. 0 is the coldest, 1 is lava. |
| Emissivity | number 0.0..1.0 | NONE | required | How much heat the surface gives. 0 is a perfect mirror, 1 is a perfect radiator. |
| Material | material: fire, glass, metal, normal, water | NONE | required | The material of the blocks in the heat picture. |
| ThermalInertia | number 0.0..1.0 | NONE | required | How slowly the block changes its temperature. 1 is the slowest. 0 is only for empty places in the picture. |
| Blocks | list of string | NONE | required | The block ids. The list must have one or more. |

## Removed keys

- $.Groups[].Mass: use ThermalInertia
