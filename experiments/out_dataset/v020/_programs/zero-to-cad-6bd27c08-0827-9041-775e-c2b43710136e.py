import sand3d as s3d
import math

OUTER_RADIUS = 45.0
INNER_RADIUS = 38.0
HEIGHT = 10.0
DETENT_HEIGHT = 2.0
DETENT_WIDTH = 4.0
SPLIT_GAP_WIDTH = 1.0
CHAMFER = 0.5
FILLET = 2.0
HOLE_RADIUS = 2.0
HOLE_COUNT = 4
HOLE_RADIAL_OFFSET = 41.0
HOLE_START_ANGLE = 30.0

profile = s3d.poly([
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS, HEIGHT - FILLET),
    s3d.arc(center=(OUTER_RADIUS - FILLET, HEIGHT - FILLET), r=FILLET, start=0, end=90),
    (INNER_RADIUS + FILLET, HEIGHT),
    s3d.arc(center=(INNER_RADIUS + FILLET, HEIGHT - FILLET), r=FILLET, start=90, end=180),
    (INNER_RADIUS, DETENT_HEIGHT),
    (INNER_RADIUS + DETENT_WIDTH, DETENT_HEIGHT),
    (INNER_RADIUS + DETENT_WIDTH, 0),
])
ring = s3d.revolve("Ring", profile)
split_tool = s3d.at(s3d.box("split cutter", 2 * OUTER_RADIUS, SPLIT_GAP_WIDTH, HEIGHT + 2), z=-7)
s3d.cut(ring, split_tool)
s3d.chamfer(ring, CHAMFER, angle=math.degrees(0.8))
holes = s3d.ring(HOLE_COUNT, HOLE_RADIAL_OFFSET, start=HOLE_START_ANGLE).move(z=HEIGHT)
s3d.hole(ring, 2 * HOLE_RADIUS, on=holes)