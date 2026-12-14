import sand3d as s3d

WIDTH = 60.0
DEPTH = 30.0
THICKNESS = 10.0
TOP_FILLET_RADIUS = 2.0
NOTCH_WIDTH = 10.0
NOTCH_HEIGHT = 6.0
NOTCH_DEPTH = 15.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_DEPTH = 8.0
CHAMFER = 0.5

part = s3d.box("Part", WIDTH, DEPTH, THICKNESS)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING))
s3d.fillet(part, TOP_FILLET_RADIUS, edges="top")
s3d.chamfer(part, CHAMFER, edges="bottom")