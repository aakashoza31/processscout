import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 10.0
CORNER_PADDING = 12.0
CBORE_HOLE_RADIUS = 2.0
CBORE_OUTER_RADIUS = 4.0
CBORE_DEPTH = 3.0
FILLET_RADIUS = 1.5
FLANGE_HEIGHT = 12.0
FLANGE_WIDTH = 6.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = 6.0
CHAMFER_SIZE = 0.8

PLATE_HALF = max(PLATE_LENGTH, PLATE_WIDTH) / 2.0
INNER_RADIUS = PLATE_HALF + 2.0
OUTER_RADIUS = INNER_RADIUS + FLANGE_WIDTH

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
flange_outer = s3d.cylinder("flange_outer", 2 * OUTER_RADIUS, FLANGE_HEIGHT)
flange_inner = s3d.cylinder("flange_inner", 2 * INNER_RADIUS, FLANGE_HEIGHT)
flange = s3d.cut(flange_outer, flange_inner)
flange = s3d.at(flange, z=PLATE_THICKNESS / 2.0)
plate = s3d.join(plate, flange)

hole_frames = s3d.grid(2, 2, PLATE_LENGTH - CORNER_PADDING, PLATE_WIDTH - CORNER_PADDING).move(z=PLATE_THICKNESS)
plate = s3d.hole(plate, 2 * CBORE_HOLE_RADIUS, on=hole_frames, cbore=(2 * CBORE_OUTER_RADIUS, CBORE_DEPTH))
plate = s3d.hole(plate, POCKET_DIAMETER, depth=POCKET_DEPTH, on=(0, 0, PLATE_THICKNESS))