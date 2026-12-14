import sand3d as s3d

OUTER_RADIUS = 635.0
INNER_RADIUS = 574.04
LENGTH = 1518.92
OFFSET = 25.4
SEGMENTS = 256

part = s3d.tube("Annular extrusion", OUTER_RADIUS * 2, INNER_RADIUS * 2, LENGTH)
part = s3d.at(part, ry=90, x=0, y=0, z=OUTER_RADIUS)
