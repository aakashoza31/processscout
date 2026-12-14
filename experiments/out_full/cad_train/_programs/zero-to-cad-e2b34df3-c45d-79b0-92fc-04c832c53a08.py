import sand3d as s3d

OUTER_DIAMETER = 80.0
OUTER_HEIGHT = 30.0
INLET_DIAMETER = 15.0
BRANCH_DISTANCE = 30.0
CHANNEL_THICKNESS = 5.0
CHANNEL_HEIGHT = 20.0
HOLE_DIAMETER = 6.0
HOLE_COUNT = 12
HOLE_CIRCLE_RADIUS = 35.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 10.0
POCKET_DEPTH = 5.0
FILLET_RADIUS = 0.5

base = s3d.cylinder("manifold", OUTER_DIAMETER, OUTER_HEIGHT)
channel = s3d.at(s3d.tube("channel", 2 * (BRANCH_DISTANCE + CHANNEL_THICKNESS / 2), INLET_DIAMETER, CHANNEL_HEIGHT), z=-CHANNEL_HEIGHT / 2)
s3d.cut(base, channel)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))
mount_offset = OUTER_DIAMETER / 2 - MOUNT_HOLE_OFFSET
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-mount_offset, -mount_offset), (mount_offset, -mount_offset), (mount_offset, mount_offset), (-mount_offset, mount_offset)])
pocket = s3d.at(s3d.box("pocket_tool", POCKET_DEPTH, POCKET_WIDTH + 2 * FILLET_RADIUS, POCKET_HEIGHT + 2 * FILLET_RADIUS), x=OUTER_DIAMETER / 2 - POCKET_DEPTH / 2, z=OUTER_HEIGHT / 2)
s3d.fillet(pocket, FILLET_RADIUS, edges="side")
s3d.cut(base, pocket)