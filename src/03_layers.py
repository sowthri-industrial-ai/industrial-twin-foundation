"""Step 3 — composition: three layers that stack into one twin."""
from pxr import Usd, UsdGeom, UsdLux, Sdf, Gf

# ---------- LAYER 1: base.usda — the geometry (the "CAD") ----------
base = Usd.Stage.CreateNew("base.usda")
UsdGeom.SetStageUpAxis(base, UsdGeom.Tokens.y)
UsdGeom.Xform.Define(base, "/World")

tank = UsdGeom.Cylinder.Define(base, "/World/Tank")
tank.GetRadiusAttr().Set(2.0); tank.GetHeightAttr().Set(5.0); tank.GetAxisAttr().Set("Y")
UsdGeom.XformCommonAPI(tank).SetTranslate(Gf.Vec3d(0,2.5,0))

pipe = UsdGeom.Cylinder.Define(base, "/World/Pipe")
pipe.GetRadiusAttr().Set(0.4); pipe.GetHeightAttr().Set(6.0); pipe.GetAxisAttr().Set("X")
UsdGeom.XformCommonAPI(pipe).SetTranslate(Gf.Vec3d(5,1,0))
base.GetRootLayer().Save()
print("LAYER 1 base.usda   — geometry only (no color)")

# ---------- LAYER 2: materials.usda — adds color OVER the base ----------
mat = Usd.Stage.CreateNew("materials.usda")
tank_over = mat.OverridePrim("/World/Tank")
UsdGeom.Gprim(tank_over).CreateDisplayColorAttr([(0.55,0.27,0.13)])   # rust brown
pipe_over = mat.OverridePrim("/World/Pipe")
UsdGeom.Gprim(pipe_over).CreateDisplayColorAttr([(0.30,0.35,0.42)])   # steel grey
mat.GetRootLayer().Save()
print("LAYER 2 materials.usda — colors only, as 'over' edits (no geometry)")

# ---------- MASTER: twin.usda — composes base + materials ----------
twin = Usd.Stage.CreateNew("twin.usda")
UsdGeom.SetStageUpAxis(twin, UsdGeom.Tokens.y)
twin.GetRootLayer().subLayerPaths = ["./materials.usda", "./base.usda"]
light = UsdLux.DistantLight.Define(twin, "/World/SunLight")
light.GetIntensityAttr().Set(3000.0)
UsdGeom.XformCommonAPI(light).SetRotate(Gf.Vec3f(-45,-20,0))
twin.GetRootLayer().Save()
print("MASTER twin.usda    — references both layers + adds a light")
print()
print("Composed twin contains:")
for prim in twin.Traverse():
    c = ""
    if prim.IsA(UsdGeom.Gprim):
        attr = UsdGeom.Gprim(prim).GetDisplayColorAttr()
        if attr and attr.Get(): c = "  color=" + str(tuple(round(x,2) for x in attr.Get()[0]))
    print("   ", prim.GetPath(), "(", prim.GetTypeName(), ")", c)
