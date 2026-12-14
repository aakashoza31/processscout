import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
HOLE_DIAMETER = 15.0
OUTER_FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=OUTER_FILLET_RADIUS), PLATE_THICKNESS)
outer = s3d.extrude("Raised perimeter rib", s3d.rect(PLATE_LENGTH + 2 * RIB_WIDTH, PLATE_WIDTH + 2 * RIB_WIDTH, r=OUTER_FILLET_RADIUS), RIB_HEIGHT)
inner = s3d.extrude("Rib opening", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=OUTER_FILLET_RADIUS), RIB_HEIGHT)
s3d.cut(outer, inner)
s3d.at(outer, z=PLATE_THICKNESS)
s3d.join(plate, outer)
s3d.hole(plate, HOLE_DIAMETER)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=30)