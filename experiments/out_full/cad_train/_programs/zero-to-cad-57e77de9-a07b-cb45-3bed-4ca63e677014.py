import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 8.0
CHAMFER = 1.2
BOSS_WIDTH = 40.0
BOSS_DEPTH = 30.0
BOSS_HEIGHT = 6.0
RIB_WIDTH = 10.0
RIB_DEPTH = 5.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 3.0
HOLE_GRID_SPACING = 40.0
HOLE_GRID_OFFSET = 15.0

plate = s3d.extrude("plate", s3d.slot(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
plate_other = s3d.at(s3d.copy(plate), x=PLATE_WIDTH / 2 - RIB_WIDTH / 2)
s3d.at(plate, x=-(PLATE_WIDTH / 2 - RIB_WIDTH / 2))
boss = s3d.at(s3d.extrude("boss", s3d.rect(BOSS_WIDTH, BOSS_DEPTH), BOSS_HEIGHT), x=PLATE_WIDTH / 2 - RIB_WIDTH / 2, z=PLATE_THICKNESS)
boss_other = s3d.at(s3d.extrude("boss_other", s3d.rect(BOSS_WIDTH, BOSS_DEPTH), BOSS_HEIGHT), x=-(PLATE_WIDTH / 2 - RIB_WIDTH / 2), z=PLATE_THICKNESS)
s3d.join(plate, plate_other, boss, boss_other)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_GRID_SPACING, 2 * HOLE_GRID_OFFSET).move(x=-(PLATE_WIDTH / 2 - RIB_WIDTH / 2)), cbore=(CBORE_DIAMETER, CBORE_DEPTH))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_GRID_SPACING, 2 * HOLE_GRID_OFFSET).move(x=PLATE_WIDTH / 2 - RIB_WIDTH / 2), cbore=(CBORE_DIAMETER, CBORE_DEPTH))