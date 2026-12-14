import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
BLOCK_THICKNESS = 12.0
CAVITY_WIDTH = 40.0
CAVITY_HEIGHT = 30.0
CAVITY_MARGIN = 2.0
STUB_WIDTH = 12.0
STUB_LENGTH = 20.0
PIN_DIAMETER = 8.0
PIN_LENGTH = 22.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIA = 5.0
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0
CAVITY_CUTTER_DEPTH = BLOCK_THICKNESS - CAVITY_MARGIN
CUTTER_EXTRA_DEPTH = 2.0
HOLE_CUTTER_DEPTH = BLOCK_THICKNESS + CUTTER_EXTRA_DEPTH
PIN_CUTTER_DEPTH = PIN_LENGTH + CUTTER_EXTRA_DEPTH

base = s3d.box("base", OUTER_WIDTH, OUTER_HEIGHT, BLOCK_THICKNESS)
s3d.pocket(base, s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), depth=CAVITY_CUTTER_DEPTH)
horizontal = s3d.at(s3d.extrude("horizontal rib", s3d.rect(CAVITY_WIDTH - 2 * CAVITY_MARGIN, RIB_THICKNESS), BLOCK_THICKNESS - 2 * CAVITY_MARGIN), z=0)
vertical = s3d.at(s3d.extrude("vertical rib", s3d.rect(RIB_THICKNESS, CAVITY_HEIGHT - 2 * CAVITY_MARGIN), BLOCK_THICKNESS - 2 * CAVITY_MARGIN), z=0)
s3d.join(base, s3d.at(horizontal, on=s3d.grid(1, 2, 0, RIB_SPACING).move(y=-RIB_SPACING / 2)), s3d.at(vertical, on=s3d.grid(3, 1, RIB_SPACING).move(x=-RIB_SPACING)))
stub_offset = OUTER_HEIGHT / 2 + STUB_LENGTH / 2
stub_frames = s3d.ring(4, stub_offset, start=90)
stubs = s3d.at(s3d.box("stub", STUB_LENGTH, STUB_WIDTH, BLOCK_THICKNESS), on=stub_frames)
s3d.join(base, stubs)
s3d.hole(base, PIN_DIAMETER, on=stub_frames)
s3d.chamfer(base, CHAMFER_SIZE)
