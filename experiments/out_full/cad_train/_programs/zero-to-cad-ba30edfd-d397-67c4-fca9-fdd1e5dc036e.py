import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
THICKNESS = 12.0
BOSS_RADIUS = ARM_WIDTH / 2.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = THICKNESS - 2.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 4.0
RIB_LENGTH = ARM_LENGTH / 2.0
RIB_HEIGHT = 3.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_DEPTH = 3.0
COUNTERSINK_SPACING = 30.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = ARM_WIDTH - 2.0 * RIB_WIDTH
SLOT_DEPTH = THICKNESS / 2.0

profile = s3d.poly([(-ARM_LENGTH / 2, -ARM_WIDTH / 2), (ARM_LENGTH / 2, -ARM_WIDTH / 2), s3d.arc(center=(ARM_LENGTH / 2, 0), r=BOSS_RADIUS, start=-90, end=90), (-ARM_LENGTH / 2, ARM_WIDTH / 2)])
part = s3d.extrude("Part", profile, THICKNESS)
rib_a = s3d.at(s3d.box("RibA", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=-ARM_LENGTH / 4, y=ARM_WIDTH / 2 - RIB_WIDTH / 2, z=THICKNESS)
rib_b = s3d.at(s3d.box("RibB", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=ARM_LENGTH / 4, y=-(ARM_WIDTH / 2 - RIB_WIDTH / 2), z=THICKNESS)
s3d.join(part, rib_a, rib_b)
s3d.pocket(part, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=part.face("top").move(x=0, y=0, z=0))
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=(ARM_LENGTH / 2, 0))
mounts = s3d.grid(2, 1, COUNTERSINK_SPACING).move(x=0, y=0)
# Position mounting holes around the arm midpoint, and countersink from the underside.
s3d.hole(part, COUNTERSINK_DIAMETER, on=mounts.move(x=0), cbore=None)
