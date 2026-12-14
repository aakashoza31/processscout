import sand3d as s3d

HALF_WIDTH = 9.98
HALF_HEIGHT = 4.8895
BASE_DEPTH = 7.239
ADDED_DEPTH = 4.699
EXTENSION = 5.2705 - HALF_HEIGHT
LOWER_ADDED_Z = BASE_DEPTH - ADDED_DEPTH

profile = s3d.poly([
    (-HALF_HEIGHT - EXTENSION, LOWER_ADDED_Z),
    (-HALF_HEIGHT, LOWER_ADDED_Z),
    (-HALF_HEIGHT, 0),
    (HALF_HEIGHT, 0),
    (HALF_HEIGHT, BASE_DEPTH),
    (-HALF_HEIGHT - EXTENSION, BASE_DEPTH),
])
solid = s3d.extrude("ParametricSolid", profile, 2 * HALF_WIDTH, on=s3d.Frame((-HALF_WIDTH, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))