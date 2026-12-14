import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 5.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 5.0
SLOT_FILLET = 1.0
CLEARANCE_HOLE_DIA = 6.0
CLEARANCE_OFFSET_X = 20.0
CLEARANCE_OFFSET_Y = 10.0
MOUNT_HOLE_DIA = 4.0
MOUNT_SPACING = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 4.0
CHAMFER_DISTANCE = 0.5

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
slot = s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 0.1)
base = s3d.cut(base, slot)
rib_length = PLATE_LENGTH - 2 * RIB_OFFSET
rib_y = PLATE_WIDTH / 2 - RIB_OFFSET
ribs = s3d.at(s3d.box("rib", rib_length, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, 2, 0, -2 * rib_y), z=PLATE_THICKNESS / 2)
base = s3d.join(base, ribs)
base = s3d.hole(base, CLEARANCE_HOLE_DIA, on=[(CLEARANCE_OFFSET_X, CLEARANCE_OFFSET_Y), (-CLEARANCE_OFFSET_X, CLEARANCE_OFFSET_Y)])
base = s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_SPACING).move(y=-rib_y))
base = s3d.chamfer(base, CHAMFER_DISTANCE, edges="side", angle=89)
