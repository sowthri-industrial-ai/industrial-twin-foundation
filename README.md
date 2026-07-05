# Industrial Digital Twin — Synthetic-Data Foundation (OpenUSD)

A composable **OpenUSD digital twin** of an industrial asset (storage tank + pipe), built as
independent, non-destructive layers — geometry, materials, and defect annotations — that compose
into a single labeled inspection scene.

This is the **foundation layer of a synthetic-data-for-perception platform**: the same layered
structure used to generate perfectly-labeled synthetic training data for industrial defect
detection, without robotics and without a GPU to author.

> Built for the industrial verticals — oil & gas, utilities, mining, manufacturing — where
> real defect imagery is scarce, dangerous to collect, and expensive to label.

---

## What this demonstrates

A digital twin is not one monolithic file. It is a **composition of independent layers**, each
owned by a different concern, merged into one "single source of truth":

| Layer | Owns | Real-world owner |
|-------|------|------------------|
| `base.usda` | Geometry — tank, pipe (dimensioned) | Engineering / CAD |
| `materials.usda` | Appearance — rust, steel (`over` edits) | Realism for synthetic data |
| `annotations.usda` | Defects + labels (type, severity, id) | Inspection / AI pipeline |
| `twin.usda` | Composition (`subLayers`) + lighting | The assembled twin |

Each layer edits independently and non-destructively. Engineering can update the CAD without
touching the defect labels; the AI pipeline can add detections without touching the geometry.
This is exactly what makes OpenUSD the standard for industrial digital twins.

## Why it matters for synthetic data

Each defect marker in `annotations.usda` carries **metadata** — `defect:type`, `defect:severity`,
`defect:id`. That metadata *is* the training label. In a full pipeline (NVIDIA Omniverse
Replicator), the renderer reads this layer, produces a photoreal image, and **automatically writes
the label** for the defect it placed — perfect labels, for free, including rare and hazardous
defects that can never be safely photographed in the field.

This repo is the GPU-free **authoring foundation** of that pipeline. The rendering, domain
randomization, and model training are the natural next stage (Omniverse Replicator → TAO).

---

## Repo structure

```
.
├── src/
│   ├── 01_hello_usd.py        # a stage with prims + attributes (the atom of a twin)
│   ├── 02_richer_scene.py     # asset types (cylinders), lighting, camera
│   ├── 03_layers.py           # composition: base + materials → one twin
│   └── 03b_annotations.py     # third layer: defects with labels (the P5 pattern)
├── scenes/                    # generated .usda layers (run the scripts to produce)
│   ├── base.usda
│   ├── materials.usda
│   ├── annotations.usda
│   └── twin.usda
├── renders/                   # example viewer captures
└── README.md
```

## Run it (GPU-free, any machine)

```bash
# isolated environment
conda create -n usd-twin python=3.11 -y
conda activate usd-twin
pip install usd-core

# author the layered twin
cd src
python 01_hello_usd.py
python 02_richer_scene.py
python 03_layers.py
python 03b_annotations.py

# view on macOS (native Quick Look via .usdz)
python -c "from pxr import UsdUtils; UsdUtils.CreateNewUsdzPackage('twin.usda','twin.usdz')"
open twin.usdz
```

## The bigger architecture

This foundation is layer ①–③ of a five-layer synthetic-data platform:

1. **Inputs** — CAD / reality-capture / sensor telemetry → USD
2. **Twin** — the composed OpenUSD scene *(this repo)*
3. **Synthetic data** — Omniverse Replicator: inject defects, domain-randomize, auto-label
4. **Train + validate** — TAO / YOLO on synthetic, validate on real, measure the sim-to-real gap
5. **Deploy + loop** — DeepStream on live feeds; detections update the twin

## Concepts covered

- **Stage / Prim / Attribute** — the vocabulary of a USD scene
- **Prim types (schemas)** — Cube, Cylinder, Sphere, Camera, DistantLight
- **`def` vs `over`** — defining prims vs. non-destructively editing prims in other layers
- **`subLayers`** — composing multiple layers into one stage (the "single source of truth")
- **Custom metadata** — attaching label data (`defect:type`, etc.) to prims

---

*Foundation phase complete — authored and viewable with no GPU. Next stage: Omniverse Replicator
for synthetic data generation and TAO for training a defect detector.*
