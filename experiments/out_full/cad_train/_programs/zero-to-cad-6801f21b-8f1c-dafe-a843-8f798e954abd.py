import sand3d as s3d
import math

SPACER_LENGTH = 80.0
SPACER_WIDTH = 50.0
SPACER_THICKNESS = 10.0
RIB_WIDTH = 15.0
RIB_HEIGHT = 5.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = SPACER_LENGTH - 20.0
CHAMFER_ANGLE_DEG = 30.0
CHAMFER_BASE = 2.0
CHAMFER_ADJACENT = CHAMFER_BASE * math.tan(math.radians(CHAMFER_ANGLE_DEG))
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 5.0
BELLOWS_WAVES = 6
BELLOWS_AMPLITUDE = 2.0

base = s3d.box("Spacer", SPACER_LENGTH, SPACER_WIDTH, SPACER_THICKNESS)
slot_depth = SPACER_WIDTH / 2 + max(SPACER_LENGTH, SPACER_WIDTH, SPACER_THICKNESS)
slot = s3d.box("Slot cutter", SLOT_LENGTH, slot_depth, SLOT_WIDTH)
slot = s3d.at(slot, y=SPACER_WIDTH / 2 - slot_depth / 2)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_BASE, edges="cut")
s3d.hole(base, HOLE_DIAMETER, on=[(-SPACER_LENGTH / 2 + HOLE_OFFSET, -SPACER_WIDTH / 2 + HOLE_OFFSET), (SPACER_LENGTH / 2 - HOLE_OFFSET, -SPACER_WIDTH / 2 + HOLE_OFFSET), (-SPACER_LENGTH / 2 + HOLE_OFFSET, SPACER_WIDTH / 2 - HOLE_OFFSET), (SPACER_LENGTH / 2 - HOLE_OFFSET, SPACER_WIDTH / 2 - HOLE_OFFSET)])
rib = s3d.box("Rib", SPACER_LENGTH, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, z=SPACER_THICKNESS)
s3d.join(base, rib)
bellows_count = BELLOWS_WAVES * 2
bellows = s3d.cylinder("Bellows cutter", 2 * BELLOWS_AMPLITUDE, RIB_HEIGHT / 2)
bellows = s3d.at(bellows, z=SPACER_THICKNESS + RIB_HEIGHT - RIB_HEIGHT / 2)
s3d.cut(base, s3d.at(bellows, on=s3d.grid(bellows_count, 1, SPACER_LENGTH / bellows_count)))