import sand3d as s3d

OUTER_HALF_WIDTH = 28.62
OUTER_HALF_HEIGHT = 38.1
PLATE_DEPTH = 25.4
SLOT_INNER_X = 11.43
SLOT_OUTER_X = 21.93
SLOT_INNER_Y = 9.5885
SLOT_OUTER_Y = 31.75
SLOT_CORNER_RADIUS = 1.651
EDGE_FILLET_RADIUS = 4.445
OUTER_CHAMFER_WIDTH = 1.5875

body = s3d.extrude("Plate", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_HEIGHT, r=6.35), PLATE_DEPTH)
s3d.chamfer(body, OUTER_CHAMFER_WIDTH, edges="top")
opening = s3d.rect(SLOT_OUTER_X - SLOT_INNER_X, SLOT_OUTER_Y - SLOT_INNER_Y, r=SLOT_CORNER_RADIUS)
frames = s3d.grid(2, 2, SLOT_OUTER_X + SLOT_INNER_X, SLOT_OUTER_Y + SLOT_INNER_Y, on=body.face("top"))
s3d.pocket(body, opening, depth=PLATE_DEPTH, on=frames)
s3d.fillet(body, EDGE_FILLET_RADIUS, edges="top bottom")