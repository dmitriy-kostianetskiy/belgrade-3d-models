# Belgrade 3D models

Cartoon-style 3D models of Belgrade landmarks, made to go with the [Toon Map Belgrade](https://github.com/dmitriy-kostianetskiy/belgrade-toon-map-style) style. They are stylised, not architecturally accurate.

| Landmark | Latitude | Longitude | Model | Dataset |
| --- | --- | --- | --- | --- |
| Hram Svetog Save | 44.798049 | 20.469204 | [model.glb](https://raw.githubusercontent.com/dmitriy-kostianetskiy/belgrade-3d-models/main/models/hram-svetog-save/model.glb) | [point.csv](models/hram-svetog-save/point.csv) |
| Beograđanka | 44.807192 | 20.463585 | [model.glb](https://raw.githubusercontent.com/dmitriy-kostianetskiy/belgrade-3d-models/main/models/beogradjanka/model.glb) | [point.csv](models/beogradjanka/point.csv) |
| Dom Narodne skupštine | 44.811685 | 20.465916 | [model.glb](https://raw.githubusercontent.com/dmitriy-kostianetskiy/belgrade-3d-models/main/models/skupstina/model.glb) | [point.csv](models/skupstina/point.csv) |

![Hram Svetog Save](models/hram-svetog-save/preview.png)

![Beograđanka](models/beogradjanka/preview.png)

![Dom Narodne skupštine](models/skupstina/preview.png)

## Using a model

Copy the model link in this form. A `github.com/.../raw/...` link does not load in the browser, because its redirect has no CORS header.

```
https://raw.githubusercontent.com/dmitriy-kostianetskiy/belgrade-3d-models/main/models/<name>/model.glb
```

Models are binary glTF, in metres, Y-up, with +X pointing east and the origin at ground level in the centre. A kepler.gl 3D layer draws one model for all its points, so each landmark has its own one-point dataset in `point.csv`: add it, create a 3D layer on it with the model's link, and keep the size scale at 1.

## Adding a model

The shared style (palette, ink outlines, painted shading, glTF export) is in `toon.py`. Outlines and positions of the buildings come from [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors.

Each landmark has its own folder in `models/` with `build.py` (the generator), `model.glb`, `preview.png` and `point.csv` (`name,lat,lng`, one row). Add a row to the table above.

```
pip install -r requirements.txt
python models/<name>/build.py models/<name>/model.glb
python render.py models/<name>/model.glb models/<name>/preview.png
```
