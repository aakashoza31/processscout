import sand3d as s3d

OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 60.0
OVERALL_HEIGHT = 30.0
WALL_THICKNESS = 2.5
CHAMFER_SIZE = 0.8
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 8.0
SLOT_SPACING = 5.0
NUM_SLOTS = 3
MOUNTING_HOLE_DIA = 3.0
MOUNTING_HOLE_OFFSET = 10.0
RIB_WIDTH = 6.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 5.0

outer = s3d.box("enclosure", OVERALL_LENGTH, OVERALL_WIDTH, OVERALL_HEIGHT)
inner = s3d.at(s3d.box("cavity", OVERALL_LENGTH - 2 * WALL_THICKNESS, OVERALL_WIDTH - 2 * WALL_THICKNESS, OVERALL_HEIGHT + WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(outer, rib)
slot_frames = s3d.grid(NUM_SLOTS, 1, SLOT_SPACING).move(x=OVERALL_LENGTH / 2 - WALL_THICKNESS / 2)
other_slot_frames = s3d.grid(NUM_SLOTS, 1, SLOT_SPACING).move(x=-(OVERALL_LENGTH / 2 - WALL_THICKNESS / 2))
slots = s3d.at(s3d.box("slot cutter", 3 * WALL_THICKNESS, SLOT_WIDTH, SLOT_HEIGHT), on=slot_frames, z=OVERALL_HEIGHT / 2)
other_slots = s3d.at(s3d.box("other slot cutter", 3 * WALL_THICKNESS, SLOT_WIDTH, SLOT_HEIGHT), on=other_slot_frames, z=OVERALL_HEIGHT / 2)
s3d.cut(outer, slots, other_slots)
holes = s3d.at(s3d.cylinder("mounting hole cutter", MOUNTING_HOLE_DIA, OVERALL_HEIGHT + 2 * WALL_THICKNESS), on=s3d.grid(2, 2, OVERALL_LENGTH - 2 * MOUNTING_HOLE_OFFSET, OVERALL_WIDTH - 2 * MOUNTING_HOLE_OFFSET), z=-WALL_THICKNESS)
s3d.cut(outer, holes)
s3d.chamfer(outer, CHAMFER_SIZE, angle=30)