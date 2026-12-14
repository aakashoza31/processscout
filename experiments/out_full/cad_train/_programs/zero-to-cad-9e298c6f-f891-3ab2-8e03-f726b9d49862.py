import sand3d as s3d

OUTER_DIAMETER = 60.0
INNER_DIAMETER = 30.0
COLLAR_WIDTH = 20.0
OUTER_FILLET_RADIUS = 5.0
KEY_WIDTH = 4.0
KEY_DEPTH = 3.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_HEAD_DIAMETER = 10.0
SET_SCREW_HEAD_DEPTH = 2.0
SET_SCREW_SHANK_LENGTH = 8.0

collar = s3d.tube("Collar", OUTER_DIAMETER, INNER_DIAMETER, COLLAR_WIDTH)
keyway = s3d.box("keyway cutter", OUTER_DIAMETER, COLLAR_WIDTH, KEY_DEPTH)
keyway = s3d.at(keyway, x=INNER_DIAMETER / 2 - KEY_DEPTH / 2 + OUTER_DIAMETER / 2, z=-KEY_DEPTH / 2)
s3d.cut(collar, keyway)
shaft = s3d.cylinder("shaft cutter", SET_SCREW_DIAMETER, SET_SCREW_HEAD_DEPTH + SET_SCREW_SHANK_LENGTH)
shaft = s3d.at(shaft, rx=90, x=(SET_SCREW_HEAD_DEPTH + SET_SCREW_SHANK_LENGTH) / 2, y=OUTER_DIAMETER / 2 - SET_SCREW_HEAD_DIAMETER / 2)
s3d.cut(collar, shaft, s3d.at(s3d.copy(shaft), rz=180))
head = s3d.cone("set screw head cutter", SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_DEPTH, d2=SET_SCREW_DIAMETER)
head = s3d.at(head, x=OUTER_DIAMETER / 2 - SET_SCREW_HEAD_DIAMETER / 2)
s3d.cut(collar, head, s3d.at(s3d.copy(head), rz=180))