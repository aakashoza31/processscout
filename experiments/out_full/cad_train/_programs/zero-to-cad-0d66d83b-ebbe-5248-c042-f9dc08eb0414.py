import sand3d as s3d

WIDTH = 40.0
DEPTH = 30.0
LENGTH = 80.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 15.0
SLOT_HEIGHT = 10.0
SLOT_COUNT = 5
CHAMFER = 0.8

part = s3d.box("Part", WIDTH, DEPTH, LENGTH)
slot = s3d.box("slot", SLOT_WIDTH + 2.0, SLOT_HEIGHT, SLOT_DEPTH)
slots = [s3d.at(s3d.copy(slot), x=WIDTH / 2 - SLOT_WIDTH / 2, z=SLOT_HEIGHT / 2 - SLOT_DEPTH / 2), s3d.at(s3d.copy(slot), x=WIDTH / 2 - SLOT_WIDTH / 2, z=SLOT_HEIGHT / 2 + (LENGTH - SLOT_HEIGHT) / 4 - SLOT_DEPTH / 2), s3d.at(s3d.copy(slot), x=WIDTH / 2 - SLOT_WIDTH / 2, z=SLOT_HEIGHT / 2 + (LENGTH - SLOT_HEIGHT) / 2 - SLOT_DEPTH / 2), s3d.at(s3d.copy(slot), x=WIDTH / 2 - SLOT_WIDTH / 2, z=SLOT_HEIGHT / 2 + 3 * (LENGTH - SLOT_HEIGHT) / 4 - SLOT_DEPTH / 2), s3d.at(slot, x=WIDTH / 2 - SLOT_WIDTH / 2, z=SLOT_HEIGHT / 2 + LENGTH - SLOT_HEIGHT - SLOT_DEPTH / 2)]
s3d.cut(part, slots)