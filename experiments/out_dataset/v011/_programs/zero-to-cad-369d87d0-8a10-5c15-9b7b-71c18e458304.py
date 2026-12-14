import sand3d as s3d
import math

BRACE_WIDTH = 80.0
BRACE_HEIGHT = 70.0
THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 6.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
CHAMFER = 1.5

leg_angle = math.degrees(math.atan2(BRACE_HEIGHT, BRACE_WIDTH / 2))
brace = s3d.extrude("brace", s3d.poly([(-BRACE_WIDTH / 2, 0), (BRACE_WIDTH / 2, 0), (0, BRACE_HEIGHT)]), THICKNESS)
slot_profile = s3d.rect(SLOT_WIDTH, SLOT_DEPTH)
left_slot = s3d.at(s3d.extrude("left slot", slot_profile, THICKNESS + 2 * THICKNESS), x=-BRACE_WIDTH / 4, y=BRACE_HEIGHT * 0.33, z=-THICKNESS)
s3d.transform(left_slot, rz=leg_angle)
right_slot = s3d.at(s3d.extrude("right slot", slot_profile, THICKNESS + 2 * THICKNESS), x=BRACE_WIDTH / 4, y=BRACE_HEIGHT * 0.33, z=-THICKNESS)
s3d.transform(right_slot, rz=-leg_angle)
s3d.cut(brace, left_slot, right_slot)
holes = s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=BRACE_HEIGHT / 3 + HOLE_SPACING_Y / 2)
s3d.hole(brace, HOLE_DIAMETER, on=holes)
s3d.chamfer(brace, CHAMFER, angle=30)