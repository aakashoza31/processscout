import sand3d as s3d

PLATE_SIZE = 80.0
PLATE_THICKNESS = 8.0
CORNER_FILLET = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 25.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
CHAMFER_DIST = 1.0

plate = s3d.extrude("plate", s3d.rect(PLATE_SIZE, PLATE_SIZE, r=CORNER_FILLET), PLATE_THICKNESS)
rib_width = PLATE_SIZE - 2 * CORNER_FILLET
horizontal_rib = s3d.at(s3d.box("horizontal rib", rib_width, RIB_THICKNESS, RIB_HEIGHT), z=PLATE_THICKNESS)
vertical_rib = s3d.at(s3d.box("vertical rib", RIB_THICKNESS, rib_width, RIB_HEIGHT), z=PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.chamfer(boss, CHAMFER_DIST, edges="top")
s3d.join(plate, horizontal_rib, vertical_rib, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))