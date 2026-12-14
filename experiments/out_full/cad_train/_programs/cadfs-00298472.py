import sand3d as s3d

HALF_WIDTH = 18
LOWER_HEIGHT = 15.5
TOP_HALF_WIDTH = 9
TOTAL_HEIGHT = 27.5
OFFSET = 25
DEPTH = 200

profile = s3d.poly([
    (0, 0),
    (-HALF_WIDTH, 0),
    (-HALF_WIDTH, LOWER_HEIGHT),
    (-TOP_HALF_WIDTH, TOTAL_HEIGHT),
    (TOP_HALF_WIDTH, TOTAL_HEIGHT),
    (HALF_WIDTH, LOWER_HEIGHT),
    (HALF_WIDTH, 0),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
part = s3d.at(part, z=0)