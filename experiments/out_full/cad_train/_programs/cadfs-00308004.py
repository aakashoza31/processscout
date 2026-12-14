import sand3d as s3d

RIGHT_X = 3.17
TOP_Y = 82.31
BOTTOM_Y = -0.237
LEFT_TOP_Y = 74.9
EXTRUSION_DEPTH = 3.175

profile = s3d.poly([
    (RIGHT_X / 2, TOP_Y - BOTTOM_Y),
    (RIGHT_X / 2, 0),
    (-RIGHT_X / 2, -BOTTOM_Y),
    (-RIGHT_X / 2, LEFT_TOP_Y - BOTTOM_Y),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.transform(part, x=-EXTRUSION_DEPTH / 2, rx=90, rz=90)