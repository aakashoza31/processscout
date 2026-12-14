import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 5.0
CENTRAL_CUTOUT_RADIUS = 12.0
ROLLED_EDGE_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_OFFSET = 20.0

base = s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=ROLLED_EDGE_RADIUS), PLATE_THICKNESS)
rib_outer = s3d.extrude("rib_outer", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
rib_inner = s3d.extrude("rib_inner", s3d.rect(PLATE_LENGTH - 2 * RIB_OFFSET, PLATE_WIDTH - 2 * RIB_OFFSET, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
rib_inner = s3d.at(rib_inner, z=PLATE_THICKNESS)
rib_outer = s3d.at(rib_outer, z=PLATE_THICKNESS)
s3d.cut(rib_outer, rib_inner)
s3d.join(base, rib_outer)
s3d.hole(base, 2 * CENTRAL_CUTOUT_RADIUS)
s3d.hole(base, MOUNTING_HOLE_DIAMETER, on=[(-PLATE_LENGTH / 2 + MOUNTING_HOLE_OFFSET, 0), (PLATE_LENGTH / 2 - MOUNTING_HOLE_OFFSET, 0)])