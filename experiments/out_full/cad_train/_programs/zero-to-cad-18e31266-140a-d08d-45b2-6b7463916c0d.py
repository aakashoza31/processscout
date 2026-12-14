import sand3d as s3d

OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
CHANNEL_LENGTH = 40.0
PROTRUSION = 5.0
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 2.0
HOLE_COUNT = 8

inner_radius = OUTER_RADIUS - WALL_THICKNESS
mid_radius = (OUTER_RADIUS + inner_radius) / 2
channel = s3d.revolve("Channel", [(inner_radius, 0), (inner_radius, CHANNEL_LENGTH), (OUTER_RADIUS, CHANNEL_LENGTH), (OUTER_RADIUS + PROTRUSION, CHANNEL_LENGTH / 2), (OUTER_RADIUS, 0)])
s3d.chamfer(channel, CHAMFER_DIST, angle=30)
s3d.hole(channel, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, mid_radius).move(z=CHANNEL_LENGTH / 2))