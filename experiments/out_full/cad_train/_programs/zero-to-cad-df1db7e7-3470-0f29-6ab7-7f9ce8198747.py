import sand3d as s3d
import math

ARM_LENGTH = 50.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 4.0
FLARE_LENGTH = 15.0
FLARE_WIDTH = 35.0
HOLE_OFFSET = 30.0
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 10.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = 15.0
SLOT_SPACING = 20.0
CUTTER_EXTRA = ARM_THICKNESS + RIB_HEIGHT
CSK_DEPTH = ((COUNTERSINK_DIAMETER - HOLE_DIAMETER) / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))

base = s3d.extrude("Arm", [(-32.5, -ARM_WIDTH/2), (17.5, -ARM_WIDTH/2), (32.5, -FLARE_WIDTH/2), (32.5, FLARE_WIDTH/2), (17.5, ARM_WIDTH/2), (-32.5, ARM_WIDTH/2)], ARM_THICKNESS)
rib = s3d.extrude("Rib", s3d.rect(ARM_WIDTH, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(5, 1, RIB_SPACING).move(x=-7.5), z=ARM_THICKNESS)
s3d.join(base, ribs)

slots = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), ARM_THICKNESS + RIB_HEIGHT + 2*CUTTER_EXTRA)
slots = s3d.at(slots, on=s3d.grid(2, 1, SLOT_SPACING).move(x=-7.5), z=-CUTTER_EXTRA)
s3d.cut(base, slots)
s3d.hole(base, HOLE_DIAMETER, on=(-2.5, 0))
cone = s3d.cone("Countersink cutter", HOLE_DIAMETER, CSK_DEPTH, d2=COUNTERSINK_DIAMETER)
cone = s3d.at(cone, x=-2.5, z=ARM_THICKNESS+RIB_HEIGHT-CSK_DEPTH)
s3d.cut(base, cone)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)