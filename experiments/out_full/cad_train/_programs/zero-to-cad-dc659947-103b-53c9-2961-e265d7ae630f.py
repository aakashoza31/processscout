import sand3d as s3d
FLANGE_RADIUS = 13.0
FLANGE_LENGTH = 10.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
flange = s3d.cylinder("BellowsShell", FLANGE_RADIUS * 2, FLANGE_LENGTH)
s3d.chamfer(flange, CHAMFER_DIST, edges="top bottom", angle=45)
s3d.hole(flange, HOLE_DIAMETER)
s3d.hole(flange, HOLE_DIAMETER, on=[(0, HOLE_SPACING / 2), (0, -HOLE_SPACING / 2)])