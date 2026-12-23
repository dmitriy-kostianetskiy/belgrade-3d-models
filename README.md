# Belgrade 3D models

Cartoon-style 3D models of Belgrade landmarks, made to go with the [Toon Map Belgrade](https://github.com/dmitriy-kostianetskiy/belgrade-toon-map-style) style. They are stylised, not architecturally accurate.

| Landmark | Latitude | Longitude | Model |
| --- | --- | --- | --- |
| Hram Svetog Save | 44.79806 | 20.46889 | [model.glb](models/hram-svetog-save/model.glb) |

![Hram Svetog Save](models/hram-svetog-save/preview.png)

## Using a model

The direct link to a model is:

```
https://raw.githubusercontent.com/dmitriy-kostianetskiy/belgrade-3d-models/main/models/<name>/model.glb
```

Models are binary glTF, in metres, Y-up, with +X pointing east and the origin at ground level in the centre. In a kepler.gl 3D layer, place one point at the coordinates above and keep the size scale at 1.

## Adding a model

Each landmark has its own folder in `models/` with `build.py` (the generator), `model.glb` and `preview.png`. Add a row to the table above.

```
pip install -r requirements.txt
python models/<name>/build.py models/<name>/model.glb
python render.py models/<name>/model.glb models/<name>/preview.png
```
