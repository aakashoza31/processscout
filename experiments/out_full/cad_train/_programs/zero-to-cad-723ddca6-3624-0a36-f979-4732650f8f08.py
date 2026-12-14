import sand3d as s3d

OUTER_DIAMETER = 60.0
TUBE_LENGTH = 40.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.0

base = s3d.cylinder("Base", OUTER_DIAMETER, TUBE_LENGTH)
groove = s3d.at(s3d.box("BaseGroove", KNURL_WIDTH, KNURL_DEPTH, TUBE_LENGTH), y=OUTER_DIAMETER / 2 - KNURL_DEPTH / 2)
s3d.cut(base, groove)
