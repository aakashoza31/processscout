import sand3d as s3d

LENGTH = 80.0
WIDTH = 50.0
THICKNESS = 6.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_SPACING = 12.0
EDGE_MARGIN = 6.0
HOLE_DIAMETER = 5.5
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
CHAMFER_DIST = 0.8
GUSSET_LENGTH = 20.0
GUSSET_WIDTH = 12.0

plate = s3d.extrude("plate", s3d.rect(LENGTH, WIDTH, chamfer=CHAMFER_DIST), THICKNESS)
ears = s3d.at(s3d.extrude("gusset", s3d.rect(GUSSET_LENGTH, GUSSET_WIDTH, chamfer=CHAMFER_DIST), THICKNESS), on=[s3d.Frame((-(LENGTH / 2 + GUSSET_LENGTH / 2), 0, 0)), s3d.Frame((LENGTH / 2 + GUSSET_LENGTH / 2, 0, 0))])
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, WIDTH - 2 * EDGE_MARGIN, chamfer=CHAMFER_DIST), RIB_HEIGHT), on=s3d.grid(6, 1, RIB_SPACING).move(x=-2), z=THICKNESS)
s3d.join(plate, ears, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))