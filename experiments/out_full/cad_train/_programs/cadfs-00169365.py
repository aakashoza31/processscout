import sand3d as s3d

LENGTH = 500.0
OUTER_WIDTH = 30.0
BOTTOM_Z = -23.9
INNER_BOTTOM_Z = -18.9
LEFT_OUTER_U = -15.09
RIGHT_OUTER_U = 15.09
LEFT_INNER_U = -10.09
RIGHT_INNER_U = 10.09
LEFT_TOP_Z = 14.26
RIGHT_TOP_Z = 21.7
HOLE_LENGTH_POSITION = 25.0
HOLE_Z = -4.82
HOLE_RADIUS = 12.5
HOLE_DEPTH = 800.0

section = s3d.poly([
    (LEFT_OUTER_U, 0),
    (RIGHT_OUTER_U, 0),
    (RIGHT_OUTER_U, RIGHT_TOP_Z - BOTTOM_Z),
    (RIGHT_INNER_U, RIGHT_TOP_Z - BOTTOM_Z),
    (RIGHT_INNER_U, INNER_BOTTOM_Z - BOTTOM_Z),
    (LEFT_INNER_U, INNER_BOTTOM_Z - BOTTOM_Z),
    (LEFT_INNER_U, LEFT_TOP_Z - BOTTOM_Z),
    (LEFT_OUTER_U, LEFT_TOP_Z - BOTTOM_Z),
])
channel = s3d.extrude("channel", section, LENGTH, on=s3d.Frame((-LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
cutter = s3d.cylinder("transverse_hole", HOLE_RADIUS * 2, HOLE_DEPTH)
cutter = s3d.at(cutter, x=HOLE_LENGTH_POSITION - LENGTH / 2, y=0, z=HOLE_Z - BOTTOM_Z, rx=90)
s3d.cut(channel, cutter)