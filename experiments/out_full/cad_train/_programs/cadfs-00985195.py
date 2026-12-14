import sand3d as s3d

LEFT_BOTTOM_X = -288.92
LEFT_TOP_X = -305.0
BOTTOM_Z = 30.0
TOP_Z = -30.0
RIGHT_X = 305.0
BOTTOM_RIGHT_X = 275.0
LOWER_ARC_START_X = 290.0
LOWER_ARC_CENTER_Z = -15.0
UPPER_ARC_RADIUS = 30.0
LOWER_ARC_RADIUS = 15.0
EXTRUSION_DEPTH = 14.0
EXTRUSION_OFFSET = 25.0
HOLE_DIAMETER = 8.0

profile = s3d.poly([
    (LEFT_BOTTOM_X, BOTTOM_Z + 30.0),
    (BOTTOM_RIGHT_X, BOTTOM_Z + 30.0),
    s3d.arc(center=(BOTTOM_RIGHT_X, 30.0), r=UPPER_ARC_RADIUS, start=90, end=0),
    (RIGHT_X, 15.0),
    s3d.arc(center=(LOWER_ARC_START_X, 15.0), r=LOWER_ARC_RADIUS, start=0, end=-90),
    (LEFT_TOP_X, TOP_Z + 30.0),
])
body = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
body = s3d.at(body, rx=90, y=EXTRUSION_DEPTH / 2)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((BOTTOM_RIGHT_X, 0, 30), normal=(0, 1, 0), up=(0, 0, 1)))