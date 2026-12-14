import sand3d as s3d

CLAMP_LENGTH = 80.0
CLAMP_WIDTH = 40.0
CLAMP_THICKNESS = 20.0
SLOT_WIDTH = 15.0
SLOT_HEIGHT = CLAMP_THICKNESS - 4.0
THREAD_HOLE_DIAMETER = 8.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
NOTCH_RADIUS = CLAMP_THICKNESS / 2.0 - 2.0
NOTCH_DEPTH = CLAMP_THICKNESS / 2.0
SLOT_DEPTH = CLAMP_THICKNESS / 2.0

base = s3d.extrude("clamp", s3d.rect(CLAMP_LENGTH, CLAMP_WIDTH, chamfer=CHAMFER_DISTANCE), CLAMP_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="bottom")
s3d.hole(base, THREAD_HOLE_DIAMETER)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=SLOT_DEPTH, on=s3d.Frame((0, CLAMP_WIDTH / 2, CLAMP_THICKNESS / 2), normal=(0, 1, 0)))
for_frame = [s3d.Frame((CLAMP_LENGTH / 2, 0, CLAMP_THICKNESS / 2), normal=(1, 0, 0)), s3d.Frame((-CLAMP_LENGTH / 2, 0, CLAMP_THICKNESS / 2), normal=(-1, 0, 0))]
s3d.pocket(base, s3d.circle(NOTCH_RADIUS * 2), depth=NOTCH_DEPTH, on=for_frame)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, CLAMP_WIDTH - 2 * CHAMFER_DISTANCE), RIB_HEIGHT), on=s3d.grid(3, 1, CLAMP_LENGTH / 2 - RIB_SPACING).move(z=CLAMP_THICKNESS))
s3d.join(base, ribs)