import sand3d as s3d

HALF_LENGTH = 38.1
HALF_WIDTH = 19.05
DEPTH = 12.7
TEXT_SIZE = 20.86
TEXT_X = -21.55
TEXT_Y = -10.55

plate = s3d.box("Plate", 2 * HALF_LENGTH, 2 * HALF_WIDTH, DEPTH)
text_profile = s3d.text("ALI", TEXT_SIZE)
cutter = s3d.extrude("ALI cutter", text_profile, DEPTH)
cutter = s3d.at(cutter, x=TEXT_X, y=TEXT_Y)
s3d.cut(plate, cutter)