import sand3d as s3d

LENGTH = 100.0
WIDTH = 30.0
THICKNESS = 15.0
KEY_SLOT_LEN = 30.0
KEY_SLOT_WIDTH = 8.0
KEY_SLOT_DEPTH = 6.0
CHAMFER = 2.0
HOLE_DIA = 6.0
HOLE_OFFSET = 20.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 8.0
RIB_SPACING = 20.0
RIB_EXTRUDE = 5.0

base = s3d.box("base", LENGTH, WIDTH, THICKNESS)
slot = s3d.at(s3d.box("key_slot", KEY_SLOT_LEN, KEY_SLOT_WIDTH, KEY_SLOT_DEPTH), x=LENGTH / 2 - KEY_SLOT_LEN / 2)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIA, on=s3d.Frame((-LENGTH / 2, WIDTH / 4, THICKNESS / 2), normal=(-1, 0, 0), up=(0, 0, 1)), csk=(HOLE_DIA * 1.5, 90))
s3d.hole(base, HOLE_DIA, on=s3d.Frame((-LENGTH / 2, -WIDTH / 4, THICKNESS / 2), normal=(-1, 0, 0), up=(0, 0, 1)), csk=(HOLE_DIA * 1.5, 90))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_EXTRUDE), on=s3d.grid(4, 1, RIB_SPACING), z=THICKNESS)
s3d.join(base, ribs)