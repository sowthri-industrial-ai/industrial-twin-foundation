"""Hello USD — the atomic unit of a digital twin: a scene with one asset."""
from pxr import Usd, UsdGeom, Gf

stage = Usd.Stage.CreateNew("hello_twin.usda")
world = UsdGeom.Xform.Define(stage, "/World")

ground = UsdGeom.Cube.Define(stage, "/World/Ground")
ground.GetSizeAttr().Set(1.0)
UsdGeom.XformCommonAPI(ground).SetScale(Gf.Vec3f(10.0, 0.1, 10.0))

asset = UsdGeom.Cube.Define(stage, "/World/Asset")
asset.GetSizeAttr().Set(2.0)
UsdGeom.XformCommonAPI(asset).SetTranslate(Gf.Vec3d(0.0, 1.0, 0.0))

cam = UsdGeom.Camera.Define(stage, "/World/InspectionCam")
UsdGeom.XformCommonAPI(cam).SetTranslate(Gf.Vec3d(8.0, 5.0, 8.0))

stage.GetRootLayer().Save()
print("Created hello_twin.usda")
for prim in stage.Traverse():
    print("   ", prim.GetPath(), "(", prim.GetTypeName(), ")")
