import sand3d as s3d

HALF_BASE = 25
BASE_HEIGHT = -18.64
APEX_HEIGHT = 35.9
HOLE_RADIUS = 10
OFFSET_DISTANCE = 25.4
DEPTH = 25.4

HEIGHT = APEX_HEIGHT - BASE_HEIGHT
HOLE_Z = -BASE_HEIGHT

profile = s3d.poly([(-HALF_BASE, 0), (HALF_BASE, 0), (0, HEIGHT)])
prism = s3d.extrude("TriangularPrism", profile, DEPTH, both=True)
s3d.hole(prism, 2 * HOLE_RADIUS, on=(0, HOLE_Z))
prism = s3d.at(prism, rx=90)
