import sand3d as s3d

BASE_WIDTH = 70.0
BASE_DEPTH = 40.0
BASE_THICKNESS = 5.0
BASE_FILLET_RADIUS = 3.0
CHAMFER_SIZE = 0.8
TAPPED_HOLE_DIAMETER = 5.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_SPACING = 10.0

bottom = s3d.at(s3d.extrude("chamfered base", s3d.rect(BASE_WIDTH - 2 * CHAMFER_SIZE, BASE_DEPTH - 2 * CHAMFER_SIZE, r=BASE_FILLET_RADIUS - CHAMFER_SIZE), CHAMFER_SIZE, taper=-45), z=RIB_HEIGHT)
upper = s3d.at(s3d.extrude("upper plate", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_FILLET_RADIUS), BASE_THICKNESS - CHAMFER_SIZE), z=RIB_HEIGHT + CHAMFER_SIZE)
plate = s3d.join(bottom, upper)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, BASE_DEPTH - 2 * RIB_SPACING, RIB_HEIGHT), on=s3d.grid(int((BASE_WIDTH - RIB_SPACING) // RIB_SPACING), 1, RIB_SPACING))
s3d.join(plate, ribs)
s3d.hole(plate, TAPPED_HOLE_DIAMETER)