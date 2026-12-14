import sand3d as s3d
LEG_TOTAL_LENGTH = 80.0
LEG_WIDTH = 12.0
THICKNESS = 8.0
PAD_WIDTH = 30.0
PAD_LENGTH = 30.0
PAD_HEIGHT = 4.0
FILLET_RADIUS = 0.8
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
HOLE_DEPTH = THICKNESS + PAD_HEIGHT

horizontal = s3d.extrude("Horizontal leg", s3d.rect(LEG_TOTAL_LENGTH, LEG_WIDTH), THICKNESS)
vertical = s3d.extrude("Vertical leg", s3d.rect(LEG_WIDTH, LEG_TOTAL_LENGTH), THICKNESS)
s3d.join(horizontal, vertical)
pad = s3d.at(s3d.extrude("Central pad", s3d.rect(PAD_WIDTH, PAD_LENGTH), PAD_HEIGHT), z=THICKNESS)
s3d.join(horizontal, pad)
s3d.fillet(horizontal, FILLET_RADIUS, edges="side")
s3d.hole(horizontal, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(0, 20), (0, 35), (0, 38), (20, 0), (35, 0), (38, 0)])