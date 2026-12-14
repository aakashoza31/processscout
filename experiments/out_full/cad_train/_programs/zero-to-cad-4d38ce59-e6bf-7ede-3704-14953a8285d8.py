import sand3d as s3d
LENGTH = 100.0
WIDTH = 20.0
HEIGHT = 10.0
MATERIAL_THICKNESS = 2.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 6.0
SLOT_SPACING = 10.0
SLOT_MARGIN = 5.0
RIB_HEIGHT = 4.0
RIB_WIDTH = WIDTH - 2 * MATERIAL_THICKNESS
RIB_LENGTH = 80.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0
USABLE_LENGTH = LENGTH - 2 * SLOT_MARGIN
SLOT_PITCH = SLOT_WIDTH + SLOT_SPACING
NUM_SLOTS = int(USABLE_LENGTH // SLOT_PITCH)
START_X = SLOT_MARGIN + SLOT_WIDTH / 2.0
rail = s3d.at(s3d.box("base rail", LENGTH, WIDTH, HEIGHT), z=-HEIGHT / 2.0)
s3d.chamfer(rail, CHAMFER_SIZE, edges="side")
rib = s3d.at(s3d.box("bottom rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=-HEIGHT / 2.0 - RIB_HEIGHT + 0.1)
s3d.join(rail, rib)
slot_depth = SLOT_HEIGHT + MATERIAL_THICKNESS + SLOT_HEIGHT
slot_z = HEIGHT / 2.0 - slot_depth / 2.0
slot_tool = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_HEIGHT, slot_depth), z=slot_z - HEIGHT / 2.0)
slot_center_x = START_X + (NUM_SLOTS - 1) * SLOT_PITCH / 2.0 - LENGTH / 2.0
slots = s3d.at(slot_tool, on=s3d.grid(NUM_SLOTS, 1, SLOT_PITCH).move(x=slot_center_x))
s3d.cut(rail, slots)
hole_frames = s3d.grid(2, 1, LENGTH - 2 * MOUNT_HOLE_OFFSET).turn(rx=90).move(z=-HEIGHT / 2.0)
s3d.hole(rail, MOUNT_HOLE_DIAMETER, on=hole_frames, depth=WIDTH)
s3d.transform(rail, z=HEIGHT / 2.0 + RIB_HEIGHT)