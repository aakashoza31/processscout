import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
CORNER_FILLET = 2.0
HOLE_DIA = 4.0
HOLE_MARGIN = 10.0
SLOT_SIZE = 6.0
SLOT_SPACING = 12.0
MARGIN = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 2.0
RIB_THICKNESS = 1.5
RIB_WIDTH = 10.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_FILLET), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_MARGIN, PLATE_WIDTH - 2 * HOLE_MARGIN))
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
rib_spacing_x = PLATE_LENGTH - 2 * RIB_WIDTH
rib_spacing_y = PLATE_WIDTH - 2 * RIB_WIDTH
rib_x = s3d.at(s3d.box("Long rib recess", rib_spacing_x, RIB_WIDTH, RIB_THICKNESS), z=0)
rib_y = s3d.at(s3d.box("Cross rib recess", RIB_WIDTH, rib_spacing_y, RIB_THICKNESS), z=0)
s3d.cut(plate, rib_x, rib_y)
spacing = SLOT_SIZE + SLOT_SPACING
cols = int((PLATE_LENGTH - 2 * MARGIN + SLOT_SPACING) // spacing)
rows = int((PLATE_WIDTH - 2 * MARGIN + SLOT_SPACING) // spacing)
start_x = -PLATE_LENGTH / 2 + MARGIN + SLOT_SIZE / 2
start_y = -PLATE_WIDTH / 2 + MARGIN + SLOT_SIZE / 2
slots = s3d.at(s3d.box("Square recess", SLOT_SIZE, SLOT_SIZE, PLATE_THICKNESS), on=s3d.grid(cols, rows, spacing, spacing).move(x=start_x - (cols - 1) * spacing / 2, y=start_y - (rows - 1) * spacing / 2), z=0)
s3d.cut(plate, slots)