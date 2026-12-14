import sand3d as s3d
LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 8.0
WEB_THICKNESS = 5.0
EDGE_CHAMFER = 0.8
HOLE_DIAMETER = 5.0
HEAD_DIAMETER = 9.0
COUNTERBORE_DEPTH = 2.0
HOLE_SPACING = 20.0
HOLE_ROWS = 2
HOLE_COLUMNS = 3
EDGE_MARGIN = 10.0

plate = s3d.extrude("solid", s3d.rect(LENGTH, WIDTH, chamfer=EDGE_CHAMFER), THICKNESS)
# The source array is centred about (-30, -10), with 20 mm pitch.
# Those locations reduce to x = -50,-30,-10 and y = -20,-0.
s3d.hole(plate, HOLE_DIAMETER, depth=THICKNESS, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(x=-30, y=-10), cbore=(HEAD_DIAMETER, COUNTERBORE_DEPTH))