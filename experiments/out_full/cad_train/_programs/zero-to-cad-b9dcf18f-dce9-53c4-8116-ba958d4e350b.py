import sand3d as s3d
import math

HUB_SIZE = 20.0
PLATE_LENGTH = 40.0
INNER_PLATE_WIDTH = 20.0
OUTER_PLATE_WIDTH = 10.0
THICKNESS = 8.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
CHAMFER_SIZE = 1.0
HEX_FLAT_TO_FLAT = 12.0
HEX_DEPTH = THICKNESS / 2.0

assembly = s3d.extrude("hub", s3d.rect(HUB_SIZE, HUB_SIZE), THICKNESS)
arm_profile = s3d.poly([(10, 9), (11, 10), (49, 5), (50, 4), (50, -4), (49, -5), (11, -10), (10, -9), (10, 9)])
arm = s3d.extrude("arm", arm_profile, THICKNESS)
arm_set = s3d.at(arm, on=s3d.ring(4, 0, start=0))
s3d.join(assembly, arm_set)
holes = s3d.ring(4, 0)
hole_frames = s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING).move(x=30)
frames = []
for f in [0, 90, 180, 270]:
    frames.extend(s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING, on=s3d.Frame((30,0,0)).turn(rz=f)))
s3d.hole(assembly, HOLE_DIAMETER, on=frames)
hex_tool = s3d.extrude("hex pocket", s3d.polygon(6, HEX_FLAT_TO_FLAT / math.cos(math.pi / 6)), HEX_DEPTH)
s3d.cut(assembly, hex_tool)