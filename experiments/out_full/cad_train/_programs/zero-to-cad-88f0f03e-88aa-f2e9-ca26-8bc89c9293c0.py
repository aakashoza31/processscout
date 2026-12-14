import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
FLANGE_LENGTH = 15.0
KNUCKLE_RADIUS = 6.0
KNUCKLE_LENGTH = 8.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = LEAF_LENGTH - 20.0
SLOT_SPACING = 12.0
CHAMFER_SIZE = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = LEAF_LENGTH / 2 - FLANGE_LENGTH / 2
RIB_HEIGHT = 2.0
RIB_THICKNESS = 1.0
RIB_SPACING = 20.0
RIB_OVERLAP = 0.5

plate = s3d.at(s3d.box("leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS), z=0.5)
knuckle = s3d.at(s3d.cylinder("knuckle", KNUCKLE_RADIUS * 2, KNUCKLE_LENGTH), z=0.5)
s3d.join(plate, knuckle)
slot_tool = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, LEAF_THICKNESS), z=3.5)
slots = s3d.at(slot_tool, on=[s3d.Frame((0, SLOT_SPACING/2, 0)), s3d.Frame((0, -SLOT_SPACING/2, 0))])
s3d.cut(plate, slots)
s3d.hole(plate, MOUNT_HOLE_DIA, on=(MOUNT_HOLE_OFFSET, 0))
rib_tool = s3d.box("rib", RIB_THICKNESS, LEAF_WIDTH-6, RIB_HEIGHT+RIB_OVERLAP)
ribs = s3d.at(rib_tool, on=[s3d.Frame((-22.5, 0, 0)), s3d.Frame((-2.5, 0, 0)), s3d.Frame((17.5, 0, 0))])
s3d.join(plate, ribs)