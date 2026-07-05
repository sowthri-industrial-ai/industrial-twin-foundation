"""Step 3b — add a THIRD layer: defect annotations. The P5 pattern in miniature."""
from pxr import Usd, UsdGeom, UsdLux, Sdf, Gf

ann = Usd.Stage.CreateNew("annotations.usda")
UsdGeom.Xform.Define(ann, "/World/Defects")

# Defect 1: corrosion patch on the tank
d1 = UsdGeom.Sphere.Define(ann, "/World/Defects/Corrosion_01")
d1.GetRadiusAttr().Set(0.35)
UsdGeom.Gprim(d1).CreateDisplayColorAttr([(0.9, 0.1, 0.1)])
UsdGeom.XformCommonAPI(d1).SetTranslate(Gf.Vec3d(1.9, 3.5, 0.3))
d1.GetPrim().CreateAttribute("defect:type", Sdf.ValueTypeNames.String).Set("corrosion")
d1.GetPrim().CreateAttribute("defect:severity", Sdf.ValueTypeNames.String).Set("moderate")
d1.GetPrim().CreateAttribute("defect:id", Sdf.ValueTypeNames.String).Set("COR-2026-001")

# Defect 2: a crack near the pipe joint
d2 = UsdGeom.Sphere.Define(ann, "/World/Defects/Crack_01")
d2.GetRadiusAttr().Set(0.25)
UsdGeom.Gprim(d2).CreateDisplayColorAttr([(1.0, 0.6, 0.0)])
UsdGeom.XformCommonAPI(d2).SetTranslate(Gf.Vec3d(3.0, 1.0, 0.3))
d2.GetPrim().CreateAttribute("defect:type", Sdf.ValueTypeNames.String).Set("crack")
d2.GetPrim().CreateAttribute("defect:severity", Sdf.ValueTypeNames.String).Set("high")
d2.GetPrim().CreateAttribute("defect:id", Sdf.ValueTypeNames.String).Set("CRK-2026-002")

ann.GetRootLayer().Save()
print("LAYER 3 annotations.usda — 2 defect markers with metadata")

twin = Usd.Stage.Open("twin.usda")
twin.GetRootLayer().subLayerPaths = ["./annotations.usda", "./materials.usda", "./base.usda"]
twin.GetRootLayer().Save()
print("twin.usda now composes: annotations + materials + base")
print()
print("The composed twin — geometry + color + defects, from 3 separate files:")
for prim in twin.Traverse():
    info = ""
    dt = prim.GetAttribute("defect:type")
    if dt and dt.Get():
        sev = prim.GetAttribute("defect:severity").Get()
        did = prim.GetAttribute("defect:id").Get()
        info = f"  <- DEFECT: {dt.Get()} / {sev} / {did}"
    print("   ", prim.GetPath(), "(", prim.GetTypeName(), ")", info)
