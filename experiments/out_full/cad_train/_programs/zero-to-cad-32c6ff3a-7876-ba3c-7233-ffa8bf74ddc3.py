import sand3d as s3d

PLATE_WIDTH = 90.0
PLATE_DEPTH = 70.0
PLATE_THICKNESS = 5.0
EDGE_CHAMFER = 1.0
HOLE_DIAMETER = 3.0
HEX_PITCH = 12.0
HEX_ROWS = 4
HEX_COLS = 5
SLOT_LENGTH = 40.0
SLOT_WIDTH = 10.0
SLOT_BEVEL_CHAMFER = 2.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 4.0
RIB_OFFSET = 15.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HEX_COLS, HEX_ROWS, HEX_PITCH, HEX_PITCH * 3 ** 0.5 / 2, stagger=True))
slot_y = PLATE_DEPTH / 2 - SLOT_WIDTH / 2 - 5
slot = s3d.extrude("Slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * EDGE_CHAMFER)
s3d.cut(plate, s3d.at(slot, y=slot_y, z=-EDGE_CHAMFER))
s3d.chamfer(plate, SLOT_BEVEL_CHAMFER, edges="side")
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, PLATE_WIDTH / 2), RIB_HEIGHT), x=RIB_OFFSET, z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.transform(plate, z=PLATE_THICKNESS / 2)
