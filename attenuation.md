# attenuation

## $: radio loss

How much signal each block takes from a radio link. Solid and NonSolid of a later file replace those of an earlier file.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Blocks | map of number | DECIBELS | {} | The loss of each block, by block id. It has priority over Tags. |
| Tags | list of block tag loss | NONE | [] | The loss of blocks by tag, in order. The first tag that a block has applies. |
| Solid | number | DECIBELS | absent | The loss of a solid block that is not in Blocks or Tags. |
| NonSolid | number | DECIBELS | absent | The loss of a block that is not solid and is not in Blocks or Tags. |

## $.Tags[]: tag loss

The loss of all blocks that have a tag.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Tag | string | NONE | required | The id of the block tag. |
| Loss | number | DECIBELS | 6.0 | The loss of a block with this tag. |

## Removed keys

- $.SolidDb: use Solid
- $.NonSolidDb: use NonSolid
- $.Tags[].Db: use Loss
