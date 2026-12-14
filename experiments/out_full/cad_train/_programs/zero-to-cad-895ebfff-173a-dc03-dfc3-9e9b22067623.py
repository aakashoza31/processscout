import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 5.0
SIDE_HEIGHT = 40.0
SIDE_THICKNESS = 5.0
BRACE_THICKNESS = 5.0
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 5.0
HOLE_SPACING = 20.0
CHAMFER_DIST = 1.0
FILLET_RADIUS = 0.5

frame = s3d.at(s3d.box("Frame", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), z=17.5)
front = s3d.at(s3d.box("Front side", BASE_LENGTH, SIDE_THICKNESS, SIDE_HEIGHT), y=20.0)
back = s3d.at(s3d.box("Back side", BASE_LENGTH, SIDE_THICKNESS, SIDE_HEIGHT), y=-5.0)
s3d.join(frame, front, back)
brace_profile = s3d.poly([(0, 22.5), (10, 22.5), (0, 62.5)])
brace = s3d.at(s3d.extrude("Brace", brace_profile, 20.0), y=-2.4, rx=90)
s3d.join(frame, brace)
s3d.hole(frame, HOLE_DIAMETER, depth=7.0, on=[s3d.Frame((0, 20, 10), normal=(0, -1, 0)), s3d.Frame((0, 20, 30), normal=(0, -1, 0)), s3d.Frame((0, -5, 10), normal=(0, 1, 0)), s3d.Frame((0, -5, 30), normal=(0, 1, 0))])
s3d.hole(frame, HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=[s3d.Frame((0, 22.5, 10), normal=(0, -1, 0)), s3d.Frame((0, 22.5, 30), normal=(0, -1, 0)), s3d.Frame((0, -7.5, 10), normal=(0, 1, 0)), s3d.Frame((0, -7.5, 30), normal=(0, 1, 0))])
s3d.chamfer(frame, FILLET_RADIUS, edges="all")