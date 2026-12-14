import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 60
PLATE_THICKNESS = 8
RIB_WIDTH = 5
RIB_HEIGHT = 6
HOLE_DIAMETER = 10
HOLE_SPACING = 30
CHAMFER_DIST = 7

outer = s3d.poly([(-PLATE_LENGTH / 2 + CHAMFER_DIST, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2 - CHAMFER_DIST, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2, -PLATE_WIDTH / 2 + CHAMFER_DIST), (PLATE_LENGTH / 2, PLATE_WIDTH / 2 - CHAMFER_DIST), (PLATE_LENGTH / 2 - CHAMFER_DIST, PLATE_WIDTH / 2), (-PLATE_LENGTH / 2 + CHAMFER_DIST, PLATE_WIDTH / 2), (-PLATE_LENGTH / 2, PLATE_WIDTH / 2 - CHAMFER_DIST), (-PLATE_LENGTH / 2, -PLATE_WIDTH / 2 + CHAMFER_DIST)])
inner_length = PLATE_LENGTH - 2 * RIB_WIDTH
inner_width = PLATE_WIDTH - 2 * RIB_WIDTH
inner = s3d.poly([(-inner_length / 2 + CHAMFER_DIST, -inner_width / 2), (inner_length / 2 - CHAMFER_DIST, -inner_width / 2), (inner_length / 2, -inner_width / 2 + CHAMFER_DIST), (inner_length / 2, inner_width / 2 - CHAMFER_DIST), (inner_length / 2 - CHAMFER_DIST, inner_width / 2), (-inner_length / 2 + CHAMFER_DIST, inner_width / 2), (-inner_length / 2, inner_width / 2 - CHAMFER_DIST), (-inner_length / 2, -inner_width / 2 + CHAMFER_DIST)])
plate = s3d.extrude("Plate", outer, PLATE_THICKNESS + RIB_HEIGHT / 2)
s3d.pocket(plate, inner, depth=RIB_HEIGHT / 2, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=[s3d.Frame((-HOLE_SPACING / 2, 0, 0)), s3d.Frame((HOLE_SPACING / 2, 0, 0)), s3d.Frame((0, 0, 0))])