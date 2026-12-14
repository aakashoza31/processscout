import sand3d as s3d

OUTER_DIAMETER = 25.4
INNER_DIAMETER = 22.225
TUBE_LENGTH = 300
HOLE_RADIUS = 9
HOLE_OFFSET = 105.0105
HOLE_DEPTH = 30
BOOLEAN_CLEARANCE = 2

body = s3d.extrude("Tube", s3d.circle(OUTER_DIAMETER), TUBE_LENGTH, both=True)
body = s3d.at(body, ry=90, z=OUTER_DIAMETER / 2)
body = s3d.hole(body, INNER_DIAMETER, depth=TUBE_LENGTH + BOOLEAN_CLEARANCE, on=s3d.Frame())
hole_frames = [s3d.Frame((-HOLE_OFFSET, 0, OUTER_DIAMETER / 2), normal=(0, 1, 0)), s3d.Frame((HOLE_OFFSET, 0, OUTER_DIAMETER / 2), normal=(0, 1, 0))]
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=hole_frames)