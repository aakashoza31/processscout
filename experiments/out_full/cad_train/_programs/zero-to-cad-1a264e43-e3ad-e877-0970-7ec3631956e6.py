import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_LENGTH = 80.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 10.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 20.0
RECESS_RADIUS = 8.0
RECESS_DEPTH = 2.0
RIB_MARGIN = 10.0
RIB_HEIGHT = 2.0
plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, r=FILLET_RADIUS), PLATE_THICKNESS), z=2.0)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=2.0)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top")
s3d.join(plate, boss)
rib = s3d.box("BottomRib", PLATE_WIDTH - 2 * RIB_MARGIN, PLATE_LENGTH - 2 * RIB_MARGIN, RIB_HEIGHT + PLATE_THICKNESS / 100)
s3d.join(plate, rib)
s3d.hole(plate, 2 * RECESS_RADIUS, depth=RECESS_DEPTH, on=s3d.Frame((0, 0, PLATE_THICKNESS + BOSS_HEIGHT + 2.0)))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))