import sand3d as s3d

BRACKET_LENGTH = 80
ARM_WIDTH = 15
THICKNESS = 8
SLOT_WIDTH = 8
SLOT_LENGTH = 30
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5
RIB_WIDTH = ARM_WIDTH * 0.4
RIB_LENGTH = (BRACKET_LENGTH / 2) - 15
RIB_THICKNESS = THICKNESS * 0.6
HALF_SPAN = BRACKET_LENGTH / 2
SLOT_DEPTH = THICKNESS + 2
HOLE_DEPTH = THICKNESS + 2
CUT_DEPTH = THICKNESS * 0.4
CUT_WIDTH = ARM_WIDTH * 0.6
CUT_LENGTH = 12

vertical = s3d.extrude("vertical bar", s3d.rect(ARM_WIDTH, BRACKET_LENGTH + ARM_WIDTH), THICKNESS)
horizontal = s3d.extrude("horizontal bar", s3d.rect(BRACKET_LENGTH + ARM_WIDTH, ARM_WIDTH), THICKNESS)
base = s3d.join(vertical, horizontal)
base = s3d.cut(base, s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH), z=-1))
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(4, HALF_SPAN))
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_THICKNESS)
rib_frames = [s3d.Frame((HALF_SPAN / 2, 0, 0)), s3d.Frame((-HALF_SPAN / 2, 0, 0)), s3d.Frame((0, HALF_SPAN / 2, 0)), s3d.Frame((0, -HALF_SPAN / 2, 0))]
ribs = s3d.at(rib, on=rib_frames)
s3d.join(base, ribs)
cut_frames = [s3d.Frame((HALF_SPAN - CUT_LENGTH / 2, 0, 0)), s3d.Frame((-HALF_SPAN + CUT_LENGTH / 2, 0, 0)), s3d.Frame((0, HALF_SPAN - CUT_LENGTH / 2, 0)), s3d.Frame((0, -HALF_SPAN + CUT_LENGTH / 2, 0))]
cutters = s3d.at(s3d.extrude("relief cutter", s3d.rect(CUT_WIDTH, CUT_LENGTH), CUT_DEPTH), on=cut_frames, z=THICKNESS / 2 - CUT_DEPTH)
s3d.cut(base, cutters)