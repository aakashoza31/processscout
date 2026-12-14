import sand3d as s3d
SIDE = 20
THICKNESS = 5
CORNER_RADIUS = 2
HOLE_RADIUS = 4
HOLE_X = 2
HOLE_Y = -2
POCKET_WIDTH = 3.5
POCKET_LENGTH = 16.5
POCKET_DEPTH = 1.2
SLOT_WIDTH = 0.6
SLOT_SPACING_OFFSET = 2
SLOT_BOTTOM = 1.2
SLOT_DEPTH = 2.5
body = s3d.extrude("Part", s3d.rect(SIDE, SIDE, r=CORNER_RADIUS), THICKNESS)
s3d.hole(body, 2 * HOLE_RADIUS, on=(HOLE_X, HOLE_Y))
recess = s3d.box("Underside recess tool", POCKET_WIDTH, POCKET_LENGTH, POCKET_DEPTH)
s3d.at(recess, x=-SIDE / 2 + POCKET_WIDTH / 2, y=-SIDE / 2 + POCKET_LENGTH / 2)
s3d.cut(body, recess)
slot1 = s3d.box("Side slot tool", SLOT_DEPTH, SLOT_WIDTH, THICKNESS - SLOT_BOTTOM)
s3d.at(slot1, x=-SIDE / 2 + SLOT_DEPTH / 2, y=-SLOT_SPACING_OFFSET-SLOT_WIDTH/2, z=SLOT_BOTTOM)
s3d.cut(body, slot1)
slot2 = s3d.box("Side slot tool", SLOT_DEPTH, SLOT_WIDTH, THICKNESS - SLOT_BOTTOM)
s3d.at(slot2, x=-SIDE / 2 + SLOT_DEPTH / 2, y=SLOT_SPACING_OFFSET+SLOT_WIDTH/2, z=SLOT_BOTTOM)
s3d.cut(body, slot2)