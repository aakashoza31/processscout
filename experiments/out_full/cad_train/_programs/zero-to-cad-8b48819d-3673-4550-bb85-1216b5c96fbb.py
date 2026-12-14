import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_OFFSET = 6.0
RIB_HEIGHT = 3.0
FILLET_RADIUS = 1.0
HOLE_DIAMETER = 6.0
CENTRAL_HOLE_DIAMETER = 12.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0
OVERLAP = 0.5

plate = s3d.box("base_plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib_outer = s3d.extrude("rib_outer", s3d.rect(PLATE_LENGTH + 2 * RIB_OFFSET, PLATE_WIDTH + 2 * RIB_OFFSET, r=FILLET_RADIUS), RIB_HEIGHT + OVERLAP)
rib_inner = s3d.extrude("rib_inner", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), RIB_HEIGHT + OVERLAP)
rib_inner = s3d.at(rib_inner, z=PLATE_THICKNESS - OVERLAP)
rib_outer = s3d.at(rib_outer, z=PLATE_THICKNESS - OVERLAP)
rib = s3d.cut(rib_outer, rib_inner)
plate = s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)