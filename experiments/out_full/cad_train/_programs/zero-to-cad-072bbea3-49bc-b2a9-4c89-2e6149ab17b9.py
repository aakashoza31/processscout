import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 6.0
CORNER_HOLE_DIAMETER = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
TAP_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_COUNT = 3
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
EDGE_CHAMFER = 1.0
BOSS_CHAMFER = 0.8
plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS), on=s3d.grid(4, 1, RIB_SPACING).move(y=-PLATE_WIDTH / 2 + 10), z=-PLATE_THICKNESS / 2)
s3d.join(plate, ribs)
s3d.hole(plate, CORNER_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 20, PLATE_WIDTH - 20))
boss = s3d.at(s3d.extrude("boss", s3d.polygon(6, BOSS_DIAMETER), BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, TAP_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
s3d.chamfer(plate, BOSS_CHAMFER, edges="top", angle=30)
