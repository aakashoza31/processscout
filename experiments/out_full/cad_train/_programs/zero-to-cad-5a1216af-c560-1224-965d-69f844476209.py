import sand3d as s3d

HEAD_DIAMETER = 40.0
HEAD_HEIGHT = 15.0
SHAFT_DIAMETER = 20.0
SHAFT_LENGTH = 60.0
KNURL_MARGIN = 5.0
KNURL_PITCH = 10.0
KNURL_HEIGHT = 1.0
SPLIT_WIDTH = 5.0
CHAMFER_DIST = 0.5

head_radius = HEAD_DIAMETER / 2.0
knurl_radius = head_radius - KNURL_MARGIN
knurl_width = KNURL_PITCH * 0.6
cutter_extra = CHAMFER_DIST

part = s3d.cylinder("head", HEAD_DIAMETER, HEAD_HEIGHT)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_DIAMETER, SHAFT_LENGTH), z=HEAD_HEIGHT)
s3d.join(part, shaft)
recess = s3d.box("knurl_recess", knurl_width, KNURL_HEIGHT, KNURL_HEIGHT + cutter_extra)
recesses = s3d.at(recess, on=s3d.ring(4, knurl_radius), z=HEAD_HEIGHT - KNURL_HEIGHT)
s3d.cut(part, recesses)
split_depth = SHAFT_DIAMETER / 2.0
split_x = SHAFT_DIAMETER / 2.0 - split_depth / 2.0
split = s3d.box("split_cutter", SPLIT_WIDTH, split_depth, HEAD_HEIGHT + SHAFT_LENGTH + cutter_extra)
s3d.at(split, x=split_x + SPLIT_WIDTH / 2.0, y=split_depth / 2.0)
s3d.cut(part, split)
s3d.chamfer(part, CHAMFER_DIST, angle=20.0)