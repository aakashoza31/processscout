import sand3d as s3d

OUTER_WIDTH = 80
OUTER_HEIGHT = 60
PLATE_THICKNESS = 4
VERTICAL_FILLET = 2
CORNER_FILLET = 1.5
BOSS_DIAMETER = 30
BOSS_HEIGHT = 8
HOLE_DIAMETER = 5
HOLE_SPACING = 15
HOLE_COLS = 5
CHAMFER_DIST = 0.5
RIB_WIDTH = 6
RIB_MARGIN = 8

plate = s3d.extrude("Plate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=VERTICAL_FILLET), PLATE_THICKNESS)
s3d.fillet(plate, CORNER_FILLET, edges="bottom")
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=0)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, 1, HOLE_SPACING))
s3d.chamfer(plate, CHAMFER_DIST, edges="top")