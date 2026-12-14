import sand3d as s3d

LENGTH = 540
WIDTH = 40
THICKNESS = 19
HOLE_DIAMETER = 6
HOLE_SPACING = 510

bar = s3d.extrude("RoundedBar", s3d.slot(LENGTH, WIDTH), THICKNESS)
s3d.hole(bar, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0)])