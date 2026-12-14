import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_ROWS = 4
HOLE_COLUMNS = 4
HOLE_ANGLE = 45.0
EDGE_FILLET = 2.0
CHAMFER_DIST = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=EDGE_FILLET), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, edges="bottom")
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
rotated = s3d.Frame().turn(rz=HOLE_ANGLE)
outer_columns = s3d.grid(2, HOLE_ROWS, (HOLE_COLUMNS - 1) * HOLE_SPACING, HOLE_SPACING, on=rotated)
inner_columns = s3d.grid(2, 2, HOLE_SPACING, (HOLE_ROWS - 1) * HOLE_SPACING, on=rotated)
s3d.hole(plate, HOLE_DIAMETER, on=outer_columns)
s3d.hole(plate, HOLE_DIAMETER, on=inner_columns)