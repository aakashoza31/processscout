import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 5.0
EDGE_CHAMFER = 1.0
EDGE_FILLET = 2.0
KEYHOLE_SLOT_LENGTH = 30.0
KEYHOLE_SLOT_WIDTH = 6.0
KEYHOLE_CIRCLE_RADIUS = 8.0
KEYHOLE_DEPTH = 4.0
KEYHOLE_OFFSET = 20.0
BLIND_HOLE_RADIUS = 4.0
BLIND_HOLE_DEPTH = 3.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
HOLE_COLS = 4
HOLE_ROWS = 3

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=EDGE_FILLET), PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top bottom")

cutter_depth = KEYHOLE_DEPTH + PLATE_THICKNESS
slot_x = PLATE_WIDTH / 2 - KEYHOLE_DEPTH / 2 + PLATE_THICKNESS / 2
slot_bar = s3d.at(s3d.box("keyhole_slot_bar", cutter_depth, KEYHOLE_SLOT_LENGTH, KEYHOLE_SLOT_WIDTH), x=slot_x - cutter_depth / 2, y=KEYHOLE_OFFSET, z=-KEYHOLE_SLOT_WIDTH / 2)
s3d.cut(plate, slot_bar)
slot_end_radius = KEYHOLE_SLOT_WIDTH / 2
for end_y in (KEYHOLE_OFFSET - KEYHOLE_SLOT_LENGTH / 2, KEYHOLE_OFFSET + KEYHOLE_SLOT_LENGTH / 2):
    end = s3d.at(s3d.cylinder("keyhole_slot_end", 2 * slot_end_radius, cutter_depth), x=slot_x - cutter_depth / 2, y=end_y, z=0, ry=90)
    s3d.cut(plate, end)
circle = s3d.at(s3d.cylinder("keyhole_circle", 2 * KEYHOLE_CIRCLE_RADIUS, cutter_depth), x=slot_x - cutter_depth / 2, y=KEYHOLE_OFFSET + KEYHOLE_SLOT_LENGTH / 2, z=0, ry=90)
s3d.cut(plate, circle)

first_holes = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y).move(z=PLATE_THICKNESS)
s3d.hole(plate, 2 * BLIND_HOLE_RADIUS, depth=BLIND_HOLE_DEPTH, on=first_holes)
second_holes = s3d.grid(HOLE_COLS, HOLE_ROWS - 1, HOLE_PITCH_X, HOLE_PITCH_Y).move(x=HOLE_PITCH_X / 2, z=PLATE_THICKNESS)
s3d.hole(plate, 2 * BLIND_HOLE_RADIUS, depth=BLIND_HOLE_DEPTH, on=second_holes)