import sand3d as s3d

FLANGE_RADIUS = 63.5
FLANGE_THICKNESS = 12.7
BARREL_RADIUS = 38.1
BARREL_LENGTH = 57.15
TOP_FLANGE_RADIUS = 50.8
HOLE_RADIUS = 6.35
SQUARE_WIDTH = 50.8
SQUARE_CENTER_X = 1.43

lower = s3d.cylinder("lower flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS)
# The five flange-sketch hole centres, rounded to 0.01 mm.
HOLE_CENTRES = [(0, -55.47), (57.00, 0), (-55.72, 0), (-55.09, 0), (0, 56.24)]
s3d.hole(lower, 2 * HOLE_RADIUS, on=HOLE_CENTRES, depth=FLANGE_THICKNESS)
barrel = s3d.at(s3d.cylinder("barrel", 2 * BARREL_RADIUS, BARREL_LENGTH), z=FLANGE_THICKNESS)
upper = s3d.at(s3d.cylinder("upper flange", 2 * TOP_FLANGE_RADIUS, FLANGE_THICKNESS), z=FLANGE_THICKNESS + BARREL_LENGTH)
s3d.join(barrel, upper)
bore_height = 2 * FLANGE_THICKNESS + BARREL_LENGTH + 2
bore = s3d.at(s3d.box("square bore tool", SQUARE_WIDTH, SQUARE_WIDTH, bore_height), x=SQUARE_CENTER_X, z=-1)
s3d.cut(lower, s3d.copy(bore))
s3d.cut(barrel, bore)