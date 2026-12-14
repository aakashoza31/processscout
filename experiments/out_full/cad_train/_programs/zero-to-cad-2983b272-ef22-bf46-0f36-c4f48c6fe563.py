import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
LIP_WIDTH = 8.0
LIP_HEIGHT = 3.0
INNER_DIAMETER = OUTER_DIAMETER - 2 * LIP_WIDTH
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_SPACING = 12.0
NUM_SLOTS = 5
MOUNTING_HOLE_DIA = 5.0
MOUNTING_RADIUS = OUTER_DIAMETER / 2 - 12.0
CHAMFER_SIZE = 0.8
RIB_DIAMETER = INNER_DIAMETER * 0.6
RIB_HEIGHT = 2.0

plate = s3d.at(s3d.cylinder("Base plate", OUTER_DIAMETER, PLATE_THICKNESS), z=RIB_HEIGHT)
lip = s3d.at(s3d.tube("Lip", OUTER_DIAMETER, INNER_DIAMETER, LIP_HEIGHT), z=RIB_HEIGHT)
s3d.join(plate, lip)
s3d.hole(plate, MOUNTING_HOLE_DIA, depth=PLATE_THICKNESS + LIP_HEIGHT + 2.0, on=s3d.ring(4, MOUNTING_RADIUS).move(z=RIB_HEIGHT + PLATE_THICKNESS))
slot_span = SLOT_LENGTH + (NUM_SLOTS - 1) * SLOT_SPACING
slot_tool = s3d.extrude("Slot clipping tool", s3d.rect(slot_span, SLOT_WIDTH), PLATE_THICKNESS + LIP_HEIGHT + 2.0)
slot_region = s3d.cylinder("Inner slot clipping region", INNER_DIAMETER, PLATE_THICKNESS + LIP_HEIGHT + 2.0)
s3d.intersect(slot_tool, slot_region)
s3d.cut(plate, s3d.at(slot_tool, z=1.0))
rib = s3d.at(s3d.extrude("Backside rib", s3d.polygon(3, RIB_DIAMETER), RIB_HEIGHT), z=0, rz=90)
s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")