import sand3d as s3d

JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 6.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
NUM_HOLES = 3
FILLET_RADIUS = 0.5
CHAMFER_SIZE = 0.1
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0

jaw = s3d.at(s3d.extrude("jaw", s3d.rect(JAW_LENGTH, JAW_WIDTH), JAW_THICKNESS), y=JAW_THICKNESS / 4)
s3d.chamfer(jaw, CHAMFER_SIZE, edges="side", angle=30)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), y=JAW_THICKNESS / 4)
s3d.join(jaw, boss)
s3d.hole(jaw, HOLE_DIAMETER, depth=JAW_THICKNESS + BOSS_HEIGHT, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(y=JAW_THICKNESS / 4))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, JAW_THICKNESS / 2, RIB_HEIGHT), on=s3d.grid(NUM_HOLES, 1, RIB_SPACING).move(y=-(JAW_WIDTH / 2 + JAW_THICKNESS / 4) + JAW_THICKNESS / 4), z=JAW_THICKNESS / 2 - RIB_HEIGHT / 2)
s3d.join(jaw, ribs)