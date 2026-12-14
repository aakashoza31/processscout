import sand3d as s3d

HALF_WIDTH = 35.475
HALF_HEIGHT = 6.935
EXTRUSION_DEPTH = 32.58
ARC_CENTER_X = -29.76
ARC_RADIUS = HALF_WIDTH - abs(ARC_CENTER_X)

profile = s3d.poly([
    (ARC_CENTER_X, HALF_HEIGHT),
    (HALF_WIDTH, HALF_HEIGHT),
    (HALF_WIDTH, -HALF_HEIGHT),
    (ARC_CENTER_X, -HALF_HEIGHT),
    s3d.arc(center=(ARC_CENTER_X, 0), r=ARC_RADIUS, start=270, end=90),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH, both=True)
s3d.at(part, z=EXTRUSION_DEPTH / 2)