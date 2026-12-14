import sand3d as s3d

WIDE_WIDTH = 114.3
NARROW_WIDTH = 50.8
JUNCTION_Y = 306.11
UPPER_Y = 661.71
LOWER_Y = -252.69
OFFSET_DISTANCE = 25.4
EXTRUSION_DEPTH = 12.7

profile = s3d.poly([
    (-WIDE_WIDTH / 2, LOWER_Y),
    (NARROW_WIDTH - WIDE_WIDTH / 2, LOWER_Y),
    (NARROW_WIDTH - WIDE_WIDTH / 2, JUNCTION_Y),
    (WIDE_WIDTH / 2, JUNCTION_Y),
    (WIDE_WIDTH / 2, UPPER_Y),
    (-WIDE_WIDTH / 2, UPPER_Y),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, z=0)