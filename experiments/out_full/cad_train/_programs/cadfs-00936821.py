import sand3d as s3d

RADIUS = 15
STRAIGHT_LENGTH = 30
DEPTH = 300
OFFSET_DISTANCE = 25

stadium = s3d.extrude("Stadium", s3d.slot(STRAIGHT_LENGTH + 2 * RADIUS, 2 * RADIUS), DEPTH)
s3d.at(stadium, rz=90, z=0)