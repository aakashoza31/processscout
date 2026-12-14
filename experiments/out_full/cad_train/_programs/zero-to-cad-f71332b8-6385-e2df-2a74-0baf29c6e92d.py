import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 8.0
SLOT_LENGTH = 45.0
SLOT_WIDTH = 8.0
SLOT_FILLET = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
CHAMFER_DIST = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_OFFSET_FROM_EDGE = 5.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DIST), PLATE_THICKNESS)
rib_center_x = PLATE_LENGTH / 2 - RIB_WIDTH / 2 - RIB_OFFSET_FROM_EDGE
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS), x=rib_center_x)
s3d.join(plate, rib)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=SLOT_FILLET), depth=PLATE_THICKNESS)
hole_y_offset = SLOT_WIDTH / 2 + HOLE_SPACING / 2
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS, on=s3d.grid(2, 2, HOLE_SPACING, 2 * hole_y_offset))