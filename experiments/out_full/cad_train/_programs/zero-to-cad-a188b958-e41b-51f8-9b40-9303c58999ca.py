import sand3d as s3d

MAX_DIM = 100.0
DISC_DIAMETER = MAX_DIM
DISC_RADIUS = DISC_DIAMETER / 2.0
DISC_THICKNESS = 12.0
HUB_DIAMETER = 30.0
HUB_RADIUS = HUB_DIAMETER / 2.0
HUB_HEIGHT = 20.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = DISC_RADIUS - HUB_RADIUS - 5.0
NUM_SLOTS = 12
CLIP_WIDTH = 10.0
CLIP_THICKNESS = 3.0
CLIP_HEIGHT = 8.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 2.0

base = s3d.at(s3d.cylinder("base disc", DISC_DIAMETER, DISC_THICKNESS), z=4)
hub = s3d.cylinder("central hub", HUB_DIAMETER, HUB_HEIGHT)
s3d.join(base, hub)
s3d.fillet(base, FILLET_RADIUS, edges="top")
slot = s3d.at(s3d.extrude("radial slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), DISC_THICKNESS/2), x=HUB_RADIUS+2.5+SLOT_LENGTH/2, z=4)
s3d.cut(base, s3d.at(slot, on=s3d.ring(NUM_SLOTS, 0)))
clip = s3d.extrude("clip tab", s3d.rect(CLIP_HEIGHT, CLIP_WIDTH, chamfer=CHAMFER_SIZE), CLIP_THICKNESS, both=True)
clip = s3d.at(clip, x=DISC_RADIUS-CLIP_THICKNESS/2, z=4, ry=90)
s3d.join(base, clip)
