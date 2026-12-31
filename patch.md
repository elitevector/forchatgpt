# patch

## $: Patch

A change of a document of a different pack. The file is data/<your pack>/patches/<folder>/<name>.json, and <folder> is the folder of the target. All other keys are the keys of that folder, and none of them is required. Write only the keys that change.

| Key | Type | Unit | Default | Description |
|---|---|---|---|---|
| Target | pack id | NONE | required | The id of the document that the patch changes, with its pack: "<pack>:<id>". |
