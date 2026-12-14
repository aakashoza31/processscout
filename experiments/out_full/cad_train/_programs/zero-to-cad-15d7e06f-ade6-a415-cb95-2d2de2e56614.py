import sand3d as s3d

OUTER_RADIUS = 50.0
PLATE_THICKNESS = 10.0
WALL_THK = 1.5
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 5.0
CSK_DIA = 6.0
CSK_ANGLE = 45.0
CSK_DEPTH = 2.0
CHAMFER_DIM = 0.5

base = s3d.cylinder("Plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
cavity = s3d.at(s3d.cylinder("Internal cavity", 2 * (OUTER_RADIUS - WALL_THK), PLATE_THICKNESS - 2 * WALL_THK), z=WALL_THK)
s3d.cut(base, cavity)
rib = s3d.at(s3d.tube("Raised annular rib", 2 * OUTER_RADIUS, 2 * (OUTER_RADIUS - RIB_WIDTH), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(base, boss)
hole_center_radius = OUTER_RADIUS - RIB_WIDTH - 5.0
s3d.hole(base, CSK_DIA, on=s3d.ring(6, hole_center_radius))
s3d.chamfer(base, CHAMFER_DIM, angle=30)
