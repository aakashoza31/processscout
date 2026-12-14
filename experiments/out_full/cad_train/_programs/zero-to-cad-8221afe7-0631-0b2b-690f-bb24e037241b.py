import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLE_COLS = 5
HOLE_SPACING_X = 18.0
HOLE_SPACING_Y = 25.0
EDGE_CLEARANCE = 10.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 1.5
INTERIOR_RIB_WIDTH = 6.0
INTERIOR_RIB_HEIGHT = 4.0
OVERLAP = 0.5

plate = s3d.extrude("Base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
peripheral = s3d.extrude("PeripheralRib", s3d.rect(PLATE_LENGTH + 2 * RIB_WIDTH, PLATE_WIDTH + 2 * RIB_WIDTH), RIB_HEIGHT)
peripheral = s3d.at(peripheral, z=PLATE_THICKNESS - OVERLAP)
s3d.chamfer(peripheral, CHAMFER_SIZE)
opening = s3d.extrude("RibOpening", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), RIB_HEIGHT + OVERLAP)
opening = s3d.at(opening, z=PLATE_THICKNESS - OVERLAP)
s3d.cut(peripheral, opening)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS - OVERLAP)
s3d.join(plate, peripheral, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))