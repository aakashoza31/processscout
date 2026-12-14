import sand3d as s3d

PLATE_WIDTH = 25.4
PLATE_LENGTH = 187.325
PLATE_DEPTH = 12.7
INNER_WIDTH = 21.59
INNER_LENGTH = 203.2
CUT_DEPTH = 10.16
HOLE_DIAMETER = 3.175

channel = s3d.box("channel", PLATE_WIDTH, PLATE_LENGTH, PLATE_DEPTH)
recess = s3d.at(s3d.box("inner_cut", INNER_WIDTH, INNER_LENGTH, CUT_DEPTH), x=-0.228, y=-0.492)
s3d.cut(channel, recess)
# Measured rear-wall hole centres, recentered from the source channel's coordinates.
REAR_HOLE_CENTRES = [(6.07, -85.01), (5.78, -76.05)]
s3d.hole(channel, HOLE_DIAMETER, on=REAR_HOLE_CENTRES)
# Measured longitudinal stations of the flange perforations, in millimetres and rounded to 0.01.
SIDE_HOLE_STATIONS = [14.33, 2.75, -5.16, -12.82, -79.60, -90.76]
# Rounded X centres mark the two longitudinal side flange walls.
for y in SIDE_HOLE_STATIONS:
    s3d.hole(channel, HOLE_DIAMETER, on=[(-11.02, y), (10.57, y)])