import sand3d as s3d

SQUARE_SIDE = 40.0
BAR_LENGTH = 300.0
FLANGE_DIAMETER = 60.0
FLANGE_DEPTH = 3.0

bar = s3d.box("SquareBar", SQUARE_SIDE, SQUARE_SIDE, BAR_LENGTH)
flange = s3d.cylinder("CircularAddition", FLANGE_DIAMETER, FLANGE_DEPTH)
s3d.join(bar, flange)