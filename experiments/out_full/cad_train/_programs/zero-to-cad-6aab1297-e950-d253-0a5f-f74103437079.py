import sand3d as s3d
DISC_RADIUS = 45.0
DISC_THICKNESS = 8.0
SPLIT_WIDTH = 8.0
KEYWAY_WIDTH = 6.0
KEYWAY_LENGTH = 30.0
OUTER_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 20.0

part = s3d.extrude("SplitGearLock", s3d.circle(2 * DISC_RADIUS), DISC_THICKNESS)
s3d.chamfer(part, OUTER_CHAMFER, edges="top")
split_depth = DISC_THICKNESS * 0.9
split_bottom = DISC_THICKNESS - split_depth
split_tool = s3d.at(s3d.box("split pocket", SPLIT_WIDTH, split_depth, split_depth), x=DISC_RADIUS - SPLIT_WIDTH / 2, z=split_bottom)
s3d.cut(part, split_tool)
clearance = OUTER_CHAMFER / 10
key_tool = s3d.at(s3d.box("keyway", KEYWAY_LENGTH + clearance, KEYWAY_WIDTH, DISC_THICKNESS + clearance), x=DISC_RADIUS - KEYWAY_LENGTH / 2 + clearance / 2)
s3d.cut(part, key_tool)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.ring(2, MOUNT_HOLE_OFFSET, start=45))