import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
SHELL_THICKNESS = 2.0
CAVITY_RADIUS = 8.0
CAVITY_DEPTH = 12.0
CAVITY_CENTER_OFFSET = -ARM_LENGTH / 2 + 30.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 25.0
HOLE_OFFSET_FROM_END = 15.0
CHAMFER_DISTANCE = 1.5
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
RIB_SPACING = 20.0

arm = s3d.extrude("arm", s3d.rect(ARM_WIDTH, ARM_LENGTH, chamfer=CHAMFER_DISTANCE), ARM_THICKNESS)
inner_width = ARM_WIDTH - 2 * SHELL_THICKNESS
inner_length = ARM_LENGTH - 2 * SHELL_THICKNESS
inner_chamfer = CHAMFER_DISTANCE - SHELL_THICKNESS * (math.sqrt(2) - 1)
interior = s3d.at(s3d.extrude("shell interior", s3d.rect(inner_width, inner_length, chamfer=inner_chamfer), ARM_THICKNESS - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(arm, interior)
cavity = s3d.at(s3d.cylinder("cavity cutter", 2 * CAVITY_RADIUS, CAVITY_DEPTH), y=CAVITY_CENTER_OFFSET, z=ARM_THICKNESS - CAVITY_DEPTH)
s3d.cut(arm, cavity)
s3d.hole(arm, HOLE_DIAMETER, depth=ARM_THICKNESS + 2 * SHELL_THICKNESS, on=s3d.grid(1, 3, 0, HOLE_SPACING))
rib_x = ARM_WIDTH / 2 - RIB_WIDTH / 2
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT), x=rib_x, z=ARM_THICKNESS - 0.01)
ribs = s3d.at(rib, on=s3d.grid(1, 3, 0, RIB_SPACING).move(y=-ARM_LENGTH / 2 + 30))
s3d.join(arm, ribs)