import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 2.0
DRILL_HOLE_DIAMETER = 5.0
DRILL_SPACING = 15.0
DRILL_MARGIN = 10.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 2.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 4.0
CHAMFER_DISTANCE = 1.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")
s3d.fillet(plate, CORNER_RADIUS, edges="top")
s3d.hole(plate, DRILL_HOLE_DIAMETER, on=s3d.grid(5, 3, DRILL_SPACING, DRILL_SPACING).move(y=-PLATE_WIDTH / 2 + DRILL_MARGIN + DRILL_SPACING))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS / 2)
s3d.join(plate, boss)
rib_center_y = PLATE_WIDTH / 2 - RIB_WIDTH / 2 - CORNER_RADIUS
rib_length = PLATE_LENGTH - 2 * CORNER_RADIUS
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_THICKNESS), y=rib_center_y)
s3d.join(plate, rib)