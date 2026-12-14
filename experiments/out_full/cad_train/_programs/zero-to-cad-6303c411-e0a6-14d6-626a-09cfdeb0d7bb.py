import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
SKIRT_WALL_THICKNESS = 2.0
RIB_PROTRUSION = 3.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
FILLET_RADIUS = 0.8

BOOLEAN_OVERLAP = SKIRT_WALL_THICKNESS / 100.0
N_X = int(PLATE_LENGTH // RIB_SPACING) + 1
N_Y = int(PLATE_WIDTH // RIB_SPACING) + 1
RIB_Y = PLATE_WIDTH / 2 + SKIRT_WALL_THICKNESS + RIB_PROTRUSION / 2
RIB_X = PLATE_LENGTH / 2 + SKIRT_WALL_THICKNESS + RIB_PROTRUSION / 2

plate = s3d.box("base_plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
skirt_outer = s3d.box("skirt_outer", PLATE_LENGTH + 2 * SKIRT_WALL_THICKNESS, PLATE_WIDTH + 2 * SKIRT_WALL_THICKNESS, PLATE_THICKNESS + RIB_HEIGHT)
skirt_inner = s3d.at(s3d.box("skirt_inner", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS + RIB_HEIGHT + BOOLEAN_OVERLAP), z=-BOOLEAN_OVERLAP / 2)
skirt = s3d.cut(skirt_outer, skirt_inner)
s3d.join(plate, skirt)

top_rib = s3d.at(s3d.box("top_rib", RIB_WIDTH, RIB_PROTRUSION + BOOLEAN_OVERLAP, RIB_HEIGHT), y=RIB_Y - BOOLEAN_OVERLAP / 2)
top_ribs = s3d.at(top_rib, on=s3d.grid(N_X, 1, RIB_SPACING))
bottom_rib = s3d.at(s3d.box("bottom_rib", RIB_WIDTH, RIB_PROTRUSION + BOOLEAN_OVERLAP, RIB_HEIGHT), y=-RIB_Y + BOOLEAN_OVERLAP / 2)
bottom_ribs = s3d.at(bottom_rib, on=s3d.grid(N_X, 1, RIB_SPACING))
right_rib = s3d.at(s3d.box("right_rib", RIB_PROTRUSION + BOOLEAN_OVERLAP, RIB_WIDTH, RIB_HEIGHT), x=RIB_X - BOOLEAN_OVERLAP / 2)
right_ribs = s3d.at(right_rib, on=s3d.grid(1, N_Y, 0, RIB_SPACING))
left_rib = s3d.at(s3d.box("left_rib", RIB_PROTRUSION + BOOLEAN_OVERLAP, RIB_WIDTH, RIB_HEIGHT), x=-RIB_X + BOOLEAN_OVERLAP / 2)
left_ribs = s3d.at(left_rib, on=s3d.grid(1, N_Y, 0, RIB_SPACING))
s3d.join(plate, top_ribs, bottom_ribs, right_ribs, left_ribs)
s3d.soften(plate, FILLET_RADIUS, angle=30)