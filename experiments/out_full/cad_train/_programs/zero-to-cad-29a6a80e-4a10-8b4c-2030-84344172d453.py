import sand3d as s3d

MAX_DIMENSION = 100.0
DISC_DIAMETER = 80.0
DISC_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
HOLE_COUNT = 12
HOLE_PITCH_RADIUS = 35.0
CHAMFER_SIZE = 2.0

base_disc = s3d.cylinder("base_disc", DISC_DIAMETER, DISC_THICKNESS)
s3d.chamfer(base_disc, CHAMFER_SIZE, edges=["top", "bottom"])
boss = s3d.cylinder("central_boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(base_disc, boss)
s3d.hole(base_disc, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PITCH_RADIUS))