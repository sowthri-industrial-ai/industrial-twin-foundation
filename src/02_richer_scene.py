"""Step 2 (viewable) — same twin, but with mesh geometry Preview can render."""
from pxr import Usd, UsdGeom, UsdLux, Gf, Sdf

stage = Usd.Stage.CreateNew("step2_viewable.usda")
UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.y)
UsdGeom.SetStageMetersPerUnit(stage, 1.0)

world = UsdGeom.Xform.Define(stage, "/World")

# Ground as a mesh plane
ground = UsdGeom.Mesh.Define(stage, "/World/Ground")
ground.CreatePointsAttr([(-10,0,-10),(10,0,-10),(10,0,10),(-10,0,10)])
ground.CreateFaceVertexCountsAttr([4])
ground.CreateFaceVertexIndicesAttr([0,1,2,3])
ground.CreateDisplayColorAttr([(0.6,0.6,0.62)])

# Tank — a capsule/cylinder using the built-in but with display color
tank = UsdGeom.Cylinder.Define(stage, "/World/Tank")
tank.GetRadiusAttr().Set(2.0)
tank.GetHeightAttr().Set(5.0)
tank.GetAxisAttr().Set("Y")
tank.CreateDisplayColorAttr([(0.7,0.7,0.75)])
UsdGeom.XformCommonAPI(tank).SetTranslate(Gf.Vec3d(0.0, 2.5, 0.0))

# Pipe
pipe = UsdGeom.Cylinder.Define(stage, "/World/Pipe")
pipe.GetRadiusAttr().Set(0.4)
pipe.GetHeightAttr().Set(6.0)
pipe.GetAxisAttr().Set("X")
pipe.CreateDisplayColorAttr([(0.55,0.6,0.65)])
UsdGeom.XformCommonAPI(pipe).SetTranslate(Gf.Vec3d(5.0, 1.0, 0.0))

# Light
light = UsdLux.DistantLight.Define(stage, "/World/SunLight")
light.GetIntensityAttr().Set(3000.0)
UsdGeom.XformCommonAPI(light).SetRotate(Gf.Vec3f(-45.0, -20.0, 0.0))

stage.GetRootLayer().Save()
print("Created step2_viewable.usda")
