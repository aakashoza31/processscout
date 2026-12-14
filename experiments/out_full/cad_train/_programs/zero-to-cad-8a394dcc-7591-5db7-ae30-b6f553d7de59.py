import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 12.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 15.0
HOLE_DIAMETER = 9.0
HOLE_SPACING = 40.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 5.0
RIB_HEIGHT = 6.0

plate = s3d.at(s3d.box("Plate", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS), z=12)
rib_x = s3d.at(s3d.box("Long underside rib", BLOCK_LENGTH - 2 * RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), z=6)
rib_y = s3d.at(s3d.box("Cross underside rib", RIB_THICKNESS, BLOCK_WIDTH - 2 * RIB_THICKNESS, RIB_HEIGHT), z=0)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=24)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top", angle=45)
s3d.join(plate, rib_x, rib_y, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))