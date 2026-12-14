import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 6.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
NUM_SLOTS = 3
SLOT_SPACING = 25.0
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 4.0
RIB_SPACING = 30.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 50.0
EDGE_CHAMFER = 0.8
FRONT_FILLET = 4.0
RIB_COUNT = int((PLATE_LENGTH - RIB_WIDTH) / RIB_SPACING) + 1
plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, SLOT_WIDTH, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING), depth=PLATE_THICKNESS)
# The three rectangular openings are slots in the source, so make their straight-sided profile explicitly.
slot_tool = s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS)
s3d.cut(plate, s3d.at(slot_tool, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING)))
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")
s3d.fillet(plate, FRONT_FILLET, edges="side")
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(plate, ribs)