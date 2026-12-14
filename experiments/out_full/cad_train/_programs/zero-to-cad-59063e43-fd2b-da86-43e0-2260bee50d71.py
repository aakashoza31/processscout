import sand3d as s3d

WIDTH = 80.0
DEPTH = 50.0
HEIGHT = 20.0
ENTRANCE_CHAMFER = 1.5
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 4.0
SLOT_DEPTH = 30.0
SLOT_PITCH = 12.0
SLOT_COUNT = 4

body = s3d.extrude("XMountSocket", s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, DEPTH / 2), (0.75 * WIDTH - WIDTH / 2, DEPTH / 2), (0.75 * WIDTH - WIDTH / 2, 0), (0.25 * WIDTH - WIDTH / 2, 0), (0.25 * WIDTH - WIDTH / 2, DEPTH / 2), (-WIDTH / 2, DEPTH / 2)]), HEIGHT)
s3d.chamfer(body, ENTRANCE_CHAMFER, edges="side")
slot = s3d.box("SlotCutter", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH + 1.0)
slot = s3d.at(slot, x=-WIDTH / 2, y=DEPTH - SLOT_DEPTH - SLOT_HEIGHT / 2 - DEPTH / 2, z=0)
s3d.cut(body, slot)