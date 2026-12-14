import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
PLATE_THICKNESS = 4.0
GAP = 6.0
CHAMFER = 0.8
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_HEIGHT = 3.0
VENT_SPACING_X = 12.0
VENT_SPACING_Y = 10.0
VENT_ROWS = 4
VENT_COLS = 5

def chamfered_box(name, w, d, h, x, y, z):
    part = s3d.extrude(name, s3d.rect(w, d), h)
    part = s3d.at(part, x=x, y=y, z=z)
    return s3d.chamfer(part, CHAMFER)

front = chamfered_box("front wall", WIDTH, HEIGHT, PLATE_THICKNESS, 0, 0, 0)
s3d.pocket(front, s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), depth=PLATE_THICKNESS,
           on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y))
back = chamfered_box("back wall", WIDTH, HEIGHT, PLATE_THICKNESS, 0, 0, PLATE_THICKNESS + GAP)
top_rib = chamfered_box("top rib", WIDTH, PLATE_THICKNESS, GAP, 0, HEIGHT / 2 - PLATE_THICKNESS / 2, PLATE_THICKNESS)
bottom_rib = chamfered_box("bottom rib", WIDTH, PLATE_THICKNESS, GAP, 0, -HEIGHT / 2 + PLATE_THICKNESS / 2, PLATE_THICKNESS)
left_rib = chamfered_box("left rib", PLATE_THICKNESS, HEIGHT - 2 * PLATE_THICKNESS, GAP, -WIDTH / 2 + PLATE_THICKNESS / 2, 0, PLATE_THICKNESS)
right_rib = chamfered_box("right rib", PLATE_THICKNESS, HEIGHT - 2 * PLATE_THICKNESS, GAP, WIDTH / 2 - PLATE_THICKNESS / 2, 0, PLATE_THICKNESS)
s3d.join(front, back, top_rib, bottom_rib, left_rib, right_rib)