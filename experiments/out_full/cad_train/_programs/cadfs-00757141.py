import sand3d as s3d
BASE_WIDTH = 28.0
BASE_LENGTH = 50.0
BASE_THICKNESS = 5.0
THROUGH_HOLE_RADIUS = 5.0
RING_INNER_RADIUS = 11.0
RING_OUTER_RADIUS = 14.0
RING_HEIGHT = 8.0
FILLET_RADIUS = 1.5
base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH), BASE_THICKNESS)
ring = s3d.tube("ring", 2 * RING_OUTER_RADIUS, 2 * RING_INNER_RADIUS, RING_HEIGHT)
s3d.fillet(ring, FILLET_RADIUS, edges="top")
s3d.at(ring, x=0, y=0, z=BASE_THICKNESS)
s3d.join(base, ring)
s3d.hole(base, 2 * THROUGH_HOLE_RADIUS, on=(0, 0))