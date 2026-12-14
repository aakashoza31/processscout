import sand3d as s3d

PROFILE_WIDTH = 38.18
PROFILE_HEIGHT = 51.89
INNER_WIDTH = 14.9
INNER_HEIGHT = 17.76
EXTRUSION_DEPTH = 25.4
EXTRUSION_OFFSET = 25.4

profile = s3d.poly([
    (-PROFILE_WIDTH, 0),
    (0, 0),
    (0, PROFILE_HEIGHT),
    (-INNER_WIDTH, PROFILE_HEIGHT),
    (-INNER_WIDTH, INNER_HEIGHT),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=PROFILE_WIDTH / 2, y=0, z=0)
