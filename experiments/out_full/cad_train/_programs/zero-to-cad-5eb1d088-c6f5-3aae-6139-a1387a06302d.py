import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.5
LATCH_WIDTH = 20.0
LATCH_HEIGHT = 10.0
LATCH_DEPTH = 6.0
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_HEIGHT = 8.0
VENT_SLOT_SPACING_X = 4.0
VENT_SLOT_SPACING_Y = 4.0
VENT_COLUMNS = 5
VENT_ROWS = 2
FILLET_RADIUS = 3.0
RIB_THICKNESS = 2.0
RIB_COUNT = 3
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET_X = 30.0
MOUNT_HOLE_OFFSET_Y = 20.0

shell = s3d.box("enclosure", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
inner = s3d.at(s3d.box("inner cut", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, OUTER_HEIGHT + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(shell, inner)
vent_tool = s3d.extrude("vent tool", s3d.rect(OUTER_WIDTH + 4 * WALL_THICKNESS, VENT_SLOT_WIDTH), VENT_SLOT_HEIGHT)
vent_frames = [s3d.Frame((0, -10, 11)), s3d.Frame((0, -10, 23)), s3d.Frame((0, -4, 11)), s3d.Frame((0, -4, 23)), s3d.Frame((0, 2, 11)), s3d.Frame((0, 2, 23)), s3d.Frame((0, 8, 11)), s3d.Frame((0, 8, 23)), s3d.Frame((0, 14, 11)), s3d.Frame((0, 14, 23))]
s3d.cut(shell, s3d.at(vent_tool, on=vent_frames))
rib_tool = s3d.at(s3d.box("rib opening", RIB_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, OUTER_HEIGHT + 4 * WALL_THICKNESS), z=-2.5)
s3d.cut(shell, s3d.at(rib_tool, on=[s3d.Frame((0, -11.25, 0)), s3d.Frame((0, 0, 0)), s3d.Frame((0, 11.25, 0))]))
mount_tool = s3d.cylinder("mount drill", MOUNT_HOLE_DIAMETER, OUTER_DEPTH + 4 * WALL_THICKNESS)
mount_frames = [s3d.Frame((-15, 0, 5), normal=(0, 1, 0)), s3d.Frame((15, 0, 5), normal=(0, 1, 0)), s3d.Frame((-15, 0, 25), normal=(0, 1, 0)), s3d.Frame((15, 0, 25), normal=(0, 1, 0))]
s3d.cut(shell, s3d.at(mount_tool, on=mount_frames))