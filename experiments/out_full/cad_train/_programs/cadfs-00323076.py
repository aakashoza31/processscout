import sand3d as s3d

PLATE_WIDTH = 114.3
PLATE_HEIGHT = 88.9
PLATE_DEPTH = 50.8
HOLE_DIAMETER = 50.8
CUT_DEPTH = 25.4
NOTCH_TOP_OFFSET = -19.05
NOTCH_BOTTOM_OFFSET = 31.75
HOLE_Y_OFFSET = 6.35

part = s3d.box("Part", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
s3d.hole(part, HOLE_DIAMETER, on=(0, HOLE_Y_OFFSET))
cut_profile = s3d.poly([(NOTCH_TOP_OFFSET, 44.45), (57.15, 44.45), (57.15, -44.45), (NOTCH_BOTTOM_OFFSET, -44.45)])
cut_tool = s3d.extrude("Diagonal cut", cut_profile, CUT_DEPTH)
s3d.cut(part, s3d.at(cut_tool, z=PLATE_DEPTH - CUT_DEPTH))
