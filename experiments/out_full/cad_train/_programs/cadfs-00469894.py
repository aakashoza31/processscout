import sand3d as s3d
OUTER_DIAMETER = 28
LENGTH = 310
CUT_WIDTH_DEPTH = 150
# Rectangular opening sketch bounds in millimetres: (x-left, x-right, z-bottom, z-top).
OPENINGS = [(-5.87, 8.31, 11.02, 50.47), (-5.43, 8.31, 91.69, 140.88), (-5.87, 7.42, 164.37, 211.35), (-6.76, 10.52, 233.07, 287.58)]
part = s3d.cylinder("Part", OUTER_DIAMETER, LENGTH)
a, b, c, d = OPENINGS[0]
s3d.cut(part, s3d.at(s3d.box("Opening 1", b-a, CUT_WIDTH_DEPTH, d-c), x=(a+b)/2, z=c))
a, b, c, d = OPENINGS[1]
s3d.cut(part, s3d.at(s3d.box("Opening 2", b-a, CUT_WIDTH_DEPTH, d-c), x=(a+b)/2, z=c))
a, b, c, d = OPENINGS[2]
s3d.cut(part, s3d.at(s3d.box("Opening 3", b-a, CUT_WIDTH_DEPTH, d-c), x=(a+b)/2, z=c))
a, b, c, d = OPENINGS[3]
s3d.cut(part, s3d.at(s3d.box("Opening 4", b-a, CUT_WIDTH_DEPTH, d-c), x=(a+b)/2, z=c))