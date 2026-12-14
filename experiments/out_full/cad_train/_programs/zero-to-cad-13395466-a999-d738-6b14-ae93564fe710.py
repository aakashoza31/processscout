import sand3d as s3d

WORM_LENGTH = 30.0
WORM_DIAMETER = 28.0
THREAD_HEIGHT = 2.0
PITCH = 10.0
STARTS = 6
SLOT_WIDTH = 1.0
SLOT_DEPTH = 1.2
NUM_SLOTS = 4

core = s3d.cylinder("core", WORM_DIAMETER - 2 * THREAD_HEIGHT, WORM_LENGTH)
ridges = s3d.thread("ridges", WORM_DIAMETER, WORM_LENGTH, PITCH / STARTS)
s3d.join(core, ridges)
slot = s3d.at(s3d.box("slot", SLOT_DEPTH, SLOT_WIDTH, WORM_LENGTH), x=WORM_DIAMETER / 2 - SLOT_DEPTH / 2)
s3d.cut(core, s3d.at(slot, on=s3d.ring(NUM_SLOTS, 0)))