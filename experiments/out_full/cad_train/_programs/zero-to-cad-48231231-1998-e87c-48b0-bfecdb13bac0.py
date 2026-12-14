import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 8.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_CLEARANCE = 2.0
NOTCH_WIDTH = OUTER_DIAMETER * 0.12
NOTCH_HEIGHT = PLATE_THICKNESS * 0.6

plate = s3d.extrude("Plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
tab = s3d.at(s3d.box("Tab", NOTCH_WIDTH, NOTCH_HEIGHT, PLATE_THICKNESS), x=OUTER_DIAMETER / 2 - NOTCH_WIDTH / 2)
plate = s3d.join(plate, tab)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)
s3d.hole(plate, INNER_DIAMETER)
side_holes = [(24, 0), (-24, 0), (36, 0), (-36, 0), (0, 24), (0, -24), (0, 36), (0, -36)]
diagonal_holes = [(12, 24), (12, -24), (-12, 24), (-12, -24), (24, 12), (24, -12), (-24, 12), (-24, -12)]
outer_holes = [(36, 12), (36, -12), (-36, 12), (-36, -12), (12, 36), (12, -36), (-12, 36), (-12, -36)]
s3d.hole(plate, HOLE_DIAMETER, on=side_holes + diagonal_holes + outer_holes)