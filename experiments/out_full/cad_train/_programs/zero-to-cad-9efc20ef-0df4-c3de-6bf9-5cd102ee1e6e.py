import sand3d as s3d

CHANNEL_HEIGHT = 60.0
CHANNEL_WIDTH = 50.0
WALL_THICKNESS = 2.0
OUTER_FILLET_RADIUS = 3.0
LENGTH = 80.0
HOLE_DIAMETER = 4.0
HOLE_CLEARANCE = 1.0
HOLE_RING_RADIUS = 15.0
CHAMFER_DISTANCE = 0.5

outer = s3d.extrude("Channel", s3d.rect(CHANNEL_WIDTH, LENGTH, r=OUTER_FILLET_RADIUS), CHANNEL_HEIGHT)
s3d.at(outer, x=-CHANNEL_WIDTH / 2)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)
inner_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
inner_length = LENGTH - 2 * WALL_THICKNESS
inner_radius = OUTER_FILLET_RADIUS - WALL_THICKNESS
cavity = s3d.extrude("Cavity", s3d.rect(inner_width, inner_length, r=inner_radius), CHANNEL_HEIGHT - 2 * WALL_THICKNESS)
s3d.at(cavity, x=-CHANNEL_WIDTH / 2, z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, HOLE_DIAMETER + HOLE_CLEARANCE, on=(HOLE_RING_RADIUS - CHANNEL_WIDTH / 2, 0), depth=CHANNEL_HEIGHT)