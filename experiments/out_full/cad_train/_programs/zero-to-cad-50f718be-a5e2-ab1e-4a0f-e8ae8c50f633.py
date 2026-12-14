import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 6.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 3.0
EDGE_FILLET = 1.5
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 10.0
CENTRAL_HOLE_DIA = 12.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_OFFSET_Y = -15.0

rib_length = PLATE_LENGTH - 2 * HOLE_OFFSET
raised_rib_width = RIB_WIDTH - 2
base = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=EDGE_FILLET), PLATE_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, rib_length, r=EDGE_FILLET), RIB_THICKNESS), z=PLATE_THICKNESS)
s3d.join(base, rib)
raised_rib = s3d.at(s3d.extrude("raised rib", s3d.rect(raised_rib_width, RIB_HEIGHT, r=EDGE_FILLET), RIB_HEIGHT), z=PLATE_THICKNESS + RIB_THICKNESS)
s3d.join(base, raised_rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
s3d.hole(base, CENTRAL_HOLE_DIA)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, r=EDGE_FILLET), PLATE_THICKNESS + EDGE_FILLET), y=SLOT_OFFSET_Y, z=-EDGE_FILLET)
s3d.cut(base, slot)