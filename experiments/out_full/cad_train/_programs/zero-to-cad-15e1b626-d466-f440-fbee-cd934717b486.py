import sand3d as s3d

BRACKET_LENGTH = 70
BRACKET_WIDTH = 30
BRACKET_THICKNESS = 5
PIVOT_DIAMETER = 12
PIVOT_OFFSET = 8
SLOT_WIDTH = 8
SLOT_HEIGHT = 3
SLOT_OFFSET = 12
RIB_HEIGHT = 3
RIB_WIDTH = 6
RIB_MARGIN = 10
PILOT_HOLE_DIAMETER = 3
PILOT_HOLE_OFFSET = 0
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 20
MOUNT_HOLE_OFFSET = 5
POCKET_DEPTH = 2
POCKET_MARGIN = 4

plate = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
pivot_x = -BRACKET_LENGTH / 2 + PIVOT_OFFSET + PIVOT_DIAMETER / 2
slot_x = BRACKET_LENGTH / 2 - SLOT_OFFSET - SLOT_WIDTH / 2
pivot_tool = s3d.at(s3d.cylinder("pivot cutter", PIVOT_DIAMETER, 20), x=pivot_x, z=-5)
s3d.cut(plate, pivot_tool)
slot_tool = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_HEIGHT, 20), x=slot_x, z=-5)
s3d.cut(plate, slot_tool)
rib = s3d.at(s3d.box("Rib", BRACKET_LENGTH - 2 * RIB_MARGIN, RIB_WIDTH, RIB_HEIGHT), z=BRACKET_THICKNESS)
s3d.join(plate, rib)
pocket_tool = s3d.at(s3d.box("pocket cutter", BRACKET_LENGTH - 2 * POCKET_MARGIN, BRACKET_WIDTH - 2 * POCKET_MARGIN, POCKET_DEPTH), z=0)
s3d.cut(plate, pocket_tool)
s3d.hole(plate, PILOT_HOLE_DIAMETER, on=(PILOT_HOLE_OFFSET, 0))
mount_x = BRACKET_LENGTH / 2 - MOUNT_HOLE_OFFSET
mount_y = BRACKET_WIDTH / 2 - MOUNT_HOLE_SPACING / 2
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(-mount_x, -mount_y), (-mount_x, mount_y), (mount_x, -mount_y), (mount_x, mount_y)])