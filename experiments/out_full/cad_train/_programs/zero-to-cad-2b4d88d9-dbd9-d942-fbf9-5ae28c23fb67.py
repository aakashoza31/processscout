import sand3d as s3d

HUB_DIAMETER = 60.0
STUB_LENGTH = 40.0
KEY_WIDTH = 10.0
KEY_DEPTH = 6.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_HEIGHT = 12.0
NUM_VENT_SLOTS = 6
VENT_SLOT_ANGLE_OFFSET = 15.0
CHAMFER_DISTANCE = 1.0

part = s3d.cylinder("Part", HUB_DIAMETER, STUB_LENGTH)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top bottom", angle=45)
keyway = s3d.extrude("keyway cutter", s3d.rect(KEY_DEPTH, KEY_WIDTH), STUB_LENGTH / 2)
keyway = s3d.at(keyway, x=HUB_DIAMETER / 2)
s3d.cut(part, keyway)

def vent(angle):
    cutter = s3d.extrude("vent cutter", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), STUB_LENGTH + 2 * CHAMFER_DISTANCE, both=True)
    cutter = s3d.at(cutter, x=HUB_DIAMETER / 2 + VENT_SLOT_WIDTH / 2, z=STUB_LENGTH / 2, rz=angle)
    s3d.cut(part, cutter)

vent(VENT_SLOT_ANGLE_OFFSET)
vent(VENT_SLOT_ANGLE_OFFSET + 60)
vent(VENT_SLOT_ANGLE_OFFSET + 120)
vent(VENT_SLOT_ANGLE_OFFSET + 180)
vent(VENT_SLOT_ANGLE_OFFSET + 240)
vent(VENT_SLOT_ANGLE_OFFSET + 300)