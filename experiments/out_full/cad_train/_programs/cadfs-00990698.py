import sand3d as s3d

FLANGE_RADIUS = 149.8
COLLAR_RADIUS = 99.8
BORE_RADIUS = 70.0
FLANGE_HEIGHT = 70.0
COLLAR_HEIGHT = 35.0
BASE_Z = 25.0
KEYWAY_WIDTH = 18.0
KEYWAY_DEPTH = 78.4
RADIAL_HOLE_RADIUS = 5.25
RADIAL_HOLE_Z = 85.0
EDGE_ROUND = 0.8

body = s3d.cylinder("Flange and collar", 2 * FLANGE_RADIUS, FLANGE_HEIGHT)
collar = s3d.at(s3d.cylinder("Collar", 2 * COLLAR_RADIUS, COLLAR_HEIGHT), z=FLANGE_HEIGHT)
s3d.join(body, collar)
body = s3d.at(body, z=BASE_Z)
s3d.hole(body, 2 * BORE_RADIUS)
keyway_length = KEYWAY_DEPTH - BORE_RADIUS
keyway = s3d.box("Keyway tool", keyway_length, 2 * KEYWAY_WIDTH, COLLAR_HEIGHT + 2)
keyway = s3d.at(keyway, x=BORE_RADIUS + keyway_length / 2, z=FLANGE_HEIGHT + (COLLAR_HEIGHT - (COLLAR_HEIGHT + 2)) / 2)
s3d.cut(body, keyway)
side_hole = s3d.cylinder("Radial hole tool", 2 * RADIAL_HOLE_RADIUS, 2 * COLLAR_RADIUS + 2)
side_hole = s3d.at(side_hole, x=0, y=0, z=RADIAL_HOLE_Z, ry=90)
s3d.cut(body, side_hole)