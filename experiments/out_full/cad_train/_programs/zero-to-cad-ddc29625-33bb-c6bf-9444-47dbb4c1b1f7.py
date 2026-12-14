import sand3d as s3d

GUARD_LENGTH = 80.0
GUARD_WIDTH = 50.0
GUARD_HEIGHT = 30.0
WALL_THICKNESS = 3.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 1.5
RIB_SPACING = 6.0
RIB_THICKNESS = 2.0
SLOT_WIDTH = 3.0
SLOT_HEIGHT = 10.0
SLOT_SPACING = 8.0
CHAMFER_DIST = 0.5

slot_count = int(GUARD_LENGTH / SLOT_SPACING)
cutter_depth = WALL_THICKNESS * 2
cutter_overrun = WALL_THICKNESS
inner_length = GUARD_LENGTH - 2 * WALL_THICKNESS
inner_width = GUARD_WIDTH - 2 * WALL_THICKNESS
inner_height = GUARD_HEIGHT - 2 * WALL_THICKNESS

solid = s3d.box("ChainGuard", GUARD_LENGTH, GUARD_WIDTH, GUARD_HEIGHT)
s3d.chamfer(solid, CHAMFER_DIST, angle=1.0)
cavity = s3d.at(s3d.box("Cavity", inner_length, inner_width, inner_height), z=WALL_THICKNESS)
s3d.cut(solid, cavity)
slots = s3d.at(s3d.box("SlotTool", SLOT_WIDTH, cutter_depth + cutter_overrun, SLOT_HEIGHT), on=s3d.grid(slot_count, 1, SLOT_SPACING), y=GUARD_WIDTH / 2 + cutter_overrun / 2)
s3d.cut(solid, slots)
slots_other = s3d.at(s3d.box("SlotToolOther", SLOT_WIDTH, cutter_depth + cutter_overrun, SLOT_HEIGHT), on=s3d.grid(slot_count, 1, SLOT_SPACING), y=-(GUARD_WIDTH / 2 + cutter_overrun / 2))
s3d.cut(solid, slots_other)