import sand3d as s3d

OUTER_RADIUS = 40.0
THICKNESS = 10.0
HOLE_RING_RADIUS = 30.0
HOLE_SIDE = 5.0
HOLE_COUNT = 12
FILLET_RADIUS = 2.0

part = s3d.cylinder("Part", OUTER_RADIUS * 2, THICKNESS)
s3d.fillet(part, FILLET_RADIUS, edges="bottom")