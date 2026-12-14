import sand3d as s3d

CHANNEL_WIDTH = 60.0
CHANNEL_HEIGHT = 8.0
CHANNEL_DEPTH = 10.0
WALL_THICKNESS = 2.0
SNAP_GROOVE_WIDTH = 4.0
SNAP_GROOVE_DEPTH = 1.5
HOLE_DIAMETER = 3.2
HOLE_OFFSET = 20.0
CHAMFER = 0.5

inner_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
cavity_depth = CHANNEL_HEIGHT - WALL_THICKNESS
groove_bottom = WALL_THICKNESS - SNAP_GROOVE_DEPTH

channel = s3d.extrude("GuideChannel", s3d.rect(CHANNEL_WIDTH, CHANNEL_DEPTH, chamfer=CHAMFER), CHANNEL_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", inner_width, CHANNEL_DEPTH, cavity_depth + WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
groove = s3d.at(s3d.box("SnapGroove", SNAP_GROOVE_WIDTH, CHANNEL_DEPTH, SNAP_GROOVE_DEPTH), z=groove_bottom)
s3d.cut(channel, groove)
s3d.hole(channel, HOLE_DIAMETER, on=[s3d.Frame((-HOLE_OFFSET, 0, 0)), s3d.Frame((HOLE_OFFSET, 0, 0))], depth=WALL_THICKNESS)