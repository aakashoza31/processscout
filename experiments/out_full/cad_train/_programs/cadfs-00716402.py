import sand3d as s3d

WIDTH = 300
DEPTH = 500
HEIGHT = 1850
BASE_OFFSET = 25
WALL = 2.5
SLOT_HEIGHT = 5
SLOT_PITCH = 10
SLOT_COUNT = 5
HOLE_RADIUS = 2

outer = s3d.box("enclosure", WIDTH, DEPTH, HEIGHT)
inner = s3d.box("inner void", WIDTH - 2 * WALL, DEPTH - WALL, HEIGHT - 2 * WALL)
s3d.at(inner, y=WALL / 2, z=WALL)
s3d.cut(outer, inner)
s3d.at(outer, z=BASE_OFFSET)

slot = s3d.box("louver tool", WALL * 2, WALL * 4, SLOT_HEIGHT)
s3d.at(slot, x=-WIDTH / 2 + WALL / 2, z=1717.5 - BASE_OFFSET)
s3d.cut(outer, slot)
slot2 = s3d.box("louver tool 2", WALL * 2, WALL * 4, SLOT_HEIGHT)
s3d.at(slot2, x=-WIDTH / 2 + WALL / 2, z=1717.5 - BASE_OFFSET - SLOT_PITCH)
s3d.cut(outer, slot2)
slot3 = s3d.box("louver tool 3", WALL * 2, WALL * 4, SLOT_HEIGHT)
s3d.at(slot3, x=-WIDTH / 2 + WALL / 2, z=1717.5 - BASE_OFFSET - 2 * SLOT_PITCH)
s3d.cut(outer, slot3)
slot4 = s3d.box("louver tool 4", WALL * 2, WALL * 4, SLOT_HEIGHT)
s3d.at(slot4, x=-WIDTH / 2 + WALL / 2, z=1717.5 - BASE_OFFSET - 3 * SLOT_PITCH)
s3d.cut(outer, slot4)
slot5 = s3d.box("louver tool 5", WALL * 2, WALL * 4, SLOT_HEIGHT)
s3d.at(slot5, x=-WIDTH / 2 + WALL / 2, z=1717.5 - BASE_OFFSET - 4 * SLOT_PITCH)
s3d.cut(outer, slot5)