import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 10.0
PAD_DIAMETER = 28.0
PAD_HEIGHT = 5.0
HOLE_DIAMETER = 11.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0
CORNER_FILLET = 1.0
EDGE_CHAMFER = 0.5
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 4.0

pad_overlap = EDGE_CHAMFER / 10
cutter_clearance = EDGE_CHAMFER
pad_actual_height = PAD_HEIGHT + pad_overlap
pocket_cutter_depth = POCKET_DEPTH + cutter_clearance

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
pad = s3d.at(s3d.cylinder("pad", PAD_DIAMETER, pad_actual_height), z=PLATE_THICKNESS - pad_overlap)
s3d.fillet(pad, CORNER_FILLET, edges="top")
s3d.join(plate, pad)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
pocket = s3d.at(s3d.extrude("pocket tool", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), pocket_cutter_depth), z=-cutter_clearance)
s3d.cut(plate, pocket)