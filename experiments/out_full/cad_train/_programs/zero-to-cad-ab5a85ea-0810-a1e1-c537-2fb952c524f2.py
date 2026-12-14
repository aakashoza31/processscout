import sand3d as s3d

WIDTH = 60.0
DEPTH = 40.0
THICKNESS = 8.0
CHAMFER = 0.5
FILLET_RADIUS = 1.0
CORNER_OFFSET = 5.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 6.5
CBORE_DEPTH = 3.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 6.0
RIB_WIDTH = 8.0
RIB_LENGTH = 20.0
RIB_THICKNESS = 4.0

plate = s3d.extrude("Plate", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), THICKNESS)
s3d.chamfer(plate, CHAMFER, edges="top", angle=45)
holes = s3d.grid(2, 2, WIDTH - 2 * CORNER_OFFSET, DEPTH - 2 * CORNER_OFFSET)
s3d.hole(plate, HOLE_DIAMETER, on=holes, cbore=(CBORE_DIAMETER, CBORE_DEPTH))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_THICKNESS), y=-DEPTH / 2 + RIB_WIDTH / 2, z=THICKNESS - RIB_THICKNESS / 2)
s3d.join(plate, boss, rib)
