import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
EDGE_MARGIN = 5.0
HOLE_DIA = 6.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 30.0
BEARING_OUTER_DIA = 22.0
BEARING_INNER_DIA = 12.0
BEARING_SEAT_DEPTH = 4.0
CHAMFER_DIST = 0.5
BOSS_WIDTH = 15.0
BOSS_HEIGHT = 10.0
BOSS_THICKNESS = 3.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_DIST), PLATE_THICKNESS)
s3d.hole(plate, BEARING_INNER_DIA, depth=PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(BEARING_OUTER_DIA), depth=BEARING_SEAT_DEPTH, on=plate.face("top"))

boss_x = -PLATE_WIDTH / 2 + EDGE_MARGIN + BOSS_WIDTH / 2
boss_y = -PLATE_HEIGHT / 2 + EDGE_MARGIN + BOSS_HEIGHT / 2
boss = s3d.at(s3d.box("Mounting boss", BOSS_WIDTH, BOSS_HEIGHT, BOSS_THICKNESS), x=boss_x, y=boss_y, z=PLATE_THICKNESS)
s3d.join(plate, boss)

hole_center_x = -PLATE_WIDTH / 2 + EDGE_MARGIN + HOLE_SPACING_X / 2 + HOLE_SPACING_X / 2
hole_center_y = -PLATE_HEIGHT / 2 + EDGE_MARGIN + HOLE_SPACING_Y / 2 + HOLE_SPACING_Y / 2
mounting_holes = s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=hole_center_x, y=hole_center_y)
s3d.hole(plate, HOLE_DIA, on=mounting_holes)
