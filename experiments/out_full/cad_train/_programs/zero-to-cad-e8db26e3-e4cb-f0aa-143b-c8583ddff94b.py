import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CORNER_FILLET_RADIUS = 4.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 8.0
HOLE_DIAMETER = 6.0
HOLE_MARGIN = 12.0
EDGE_CHAMFER = 0.5
OVERLAP = 0.2

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_FILLET_RADIUS), PLATE_THICKNESS)
rib_outer = s3d.extrude("rib_outer", s3d.rect(PLATE_LENGTH + 2 * RIB_THICKNESS, PLATE_WIDTH + 2 * RIB_THICKNESS, chamfer=EDGE_CHAMFER), RIB_HEIGHT)
rib_inner = s3d.extrude("rib_inner", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), RIB_HEIGHT + 2 * OVERLAP)
rib_inner = s3d.at(rib_inner, z=PLATE_THICKNESS - 2 * OVERLAP)
rib_outer = s3d.at(rib_outer, z=PLATE_THICKNESS - OVERLAP)
s3d.cut(rib_outer, rib_inner)
s3d.join(plate, rib_outer)
holes = s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_MARGIN, PLATE_WIDTH - 2 * HOLE_MARGIN)
s3d.hole(plate, HOLE_DIAMETER, on=holes)