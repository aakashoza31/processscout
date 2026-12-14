import sand3d as s3d

PIPE_CENTER_RADIUS = 30.0
PIPE_OD = 12.0
PIPE_ID = 8.0
FLANGE_OUTER_RADIUS = 30.0
FLANGE_THICKNESS = 5.0
BOLT_HOLE_DIA = 3.0
BOLT_CIRCLE_RADIUS = 20.0
BOLT_HOLE_QTY = 4
TAP_DIA = 6.0
TAP_LENGTH = 15.0
CHAMFER_SIZE = 0.8

flange = s3d.at(s3d.cylinder("Flange", 2 * FLANGE_OUTER_RADIUS, FLANGE_THICKNESS), x=0, y=FLANGE_THICKNESS / 2, z=FLANGE_OUTER_RADIUS, rx=90)
hole_plane = s3d.Frame((0, FLANGE_THICKNESS / 2, FLANGE_OUTER_RADIUS), normal=(0, 1, 0))
s3d.hole(flange, PIPE_OD, on=hole_plane)
s3d.hole(flange, BOLT_HOLE_DIA, on=s3d.ring(BOLT_HOLE_QTY, BOLT_CIRCLE_RADIUS, on=hole_plane))
s3d.chamfer(flange, CHAMFER_SIZE, angle=45)