import sand3d as s3d

MODULE = 4.0
TEETH = 14
THICKNESS = 10.0
BORE_DIAMETER = 15.0
CHAMFER_SIZE = 1.0
GROOVE_DEPTH = 4.0
GROOVE_WIDTH = 2.0

gear = s3d.gear("Gear", TEETH, MODULE, THICKNESS, bore=BORE_DIAMETER, angle=20.0)
# The source subtracts an annular cutter from the outermost 4 mm of radius,
# over the bottom 2 mm of the gear thickness.
groove = s3d.tube("O-ring groove tool", MODULE * (TEETH + 2), MODULE * (TEETH + 2) - 2 * GROOVE_DEPTH, GROOVE_WIDTH)
s3d.cut(gear, groove)
