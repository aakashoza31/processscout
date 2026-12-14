import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
FLANGE_RADIUS = 30.0
FLANGE_HEIGHT = 6.0
HOLE_DIAMETER = 10.5
HOLE_OFFSET = FLANGE_RADIUS - 5.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 2.0
RIB_MARGIN = 5.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 4.0
CHAMFER_SIZE = 1.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE)
flange = s3d.at(s3d.cylinder("Flange", 2 * FLANGE_RADIUS, FLANGE_HEIGHT), z=PLATE_THICKNESS)
s3d.chamfer(flange, CHAMFER_SIZE)
s3d.join(plate, flange)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(3, HOLE_OFFSET, start=0, angle=240).move(z=PLATE_THICKNESS + FLANGE_HEIGHT))
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(2, 2, PLATE_LENGTH - 2 * RIB_MARGIN - RIB_WIDTH, PLATE_WIDTH - 2 * RIB_MARGIN - RIB_THICKNESS), z=-RIB_HEIGHT)
s3d.join(plate, ribs)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top bottom")