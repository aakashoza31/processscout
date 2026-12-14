import sand3d as s3d

WIDTH = 19.0
HEIGHT = 34.0
DEPTH = 9.0
WALL = 2.0
VERTICAL_SLOT_WIDTH = 4.0
VERTICAL_SLOT_HEIGHT = 25.0
HORIZONTAL_SLOT_WIDTH = 12.0
HORIZONTAL_SLOT_HEIGHT = 4.0
SLOT_CORNER_RADIUS = 2.0
NOTCH_INNER_Y = 12.5
NOTCH_OUTER_Y = 15.5
NOTCH_DEPTH = 1.9
CHAMFER_WIDTH = 1.5

body = s3d.box("Enclosure", WIDTH, HEIGHT, DEPTH)
cavity = s3d.at(s3d.box("Interior cavity", WIDTH - 2 * WALL, HEIGHT - 2 * WALL, DEPTH), z=WALL)
s3d.cut(body, cavity)
vertical = s3d.at(s3d.box("Vertical slot", VERTICAL_SLOT_WIDTH, VERTICAL_SLOT_HEIGHT, WALL * 3), z=-WALL)
s3d.fillet(vertical, SLOT_CORNER_RADIUS, edges="all")
horizontal = s3d.at(s3d.box("Horizontal slot", HORIZONTAL_SLOT_WIDTH, HORIZONTAL_SLOT_HEIGHT, WALL * 3), z=-WALL)
s3d.fillet(horizontal, SLOT_CORNER_RADIUS, edges="all")
s3d.cut(body, vertical, horizontal)
notch_height = NOTCH_OUTER_Y - NOTCH_INNER_Y
notches = s3d.at(s3d.box("End notch", WIDTH + 2, notch_height, NOTCH_DEPTH), on=s3d.grid(1, 2, 0, 2 * (NOTCH_INNER_Y + NOTCH_OUTER_Y) / 2).move(z=DEPTH - NOTCH_DEPTH))
s3d.cut(body, notches)
