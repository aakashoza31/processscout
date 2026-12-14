import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
SPLIT_GAP = 2.0
SPLIT_DEPTH = PLATE_THICKNESS * 0.6
CHAMFER_DIM = 0.4
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 3.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
groove = s3d.extrude("groove", s3d.rect(SPLIT_GAP, PLATE_LENGTH), SPLIT_DEPTH)
s3d.cut(plate, groove)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * HOLE_SPACING, PLATE_LENGTH / 2))
rib_left = s3d.at(s3d.box("rib", RIB_THICKNESS, PLATE_LENGTH - 2 * HOLE_SPACING, RIB_HEIGHT), x=-PLATE_WIDTH / 4)
rib_right = s3d.at(s3d.copy(rib_left), x=PLATE_WIDTH / 4)
s3d.join(plate, rib_left, rib_right)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=s3d.Frame((0, 0, BOSS_HEIGHT)))
s3d.chamfer(plate, CHAMFER_DIM, edges="side")