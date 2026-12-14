import sand3d as s3d

OUTER_DIA = 80.0
FLANGE_DIA = 100.0
CAP_HEIGHT = 40.0
FLANGE_THICKNESS = 8.0
WALL_THICKNESS = 5.0
BOSS_DIA = 30.0
BOSS_HEIGHT = 20.0
HOLE_DIA = 10.0
NUM_HOLES = 6
CHAMFER_SIZE = 2.0

body_height = CAP_HEIGHT - FLANGE_THICKNESS
inner_radius = OUTER_DIA / 2 - WALL_THICKNESS
boss_offset = inner_radius - BOSS_DIA / 2 + 0.5
hole_pattern_radius = FLANGE_DIA / 2 - 12.0
body = s3d.cylinder("cap", OUTER_DIA, body_height)
flange = s3d.at(s3d.cylinder("flange", FLANGE_DIA, FLANGE_THICKNESS), z=body_height)
s3d.join(body, flange)
cavity = s3d.cylinder("cavity", inner_radius * 2, body_height)
s3d.cut(body, cavity)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), x=boss_offset)
s3d.join(body, boss)
s3d.hole(body, HOLE_DIA, on=s3d.ring(NUM_HOLES, hole_pattern_radius))
s3d.chamfer(body, CHAMFER_SIZE, edges="top")