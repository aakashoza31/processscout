import sand3d as s3d

OUTER_RADIUS = 45
FLANGE_THICKNESS = 8
POCKET_RADIUS = 20
POCKET_DEPTH = FLANGE_THICKNESS - 2
HOLE_DIAMETER = 5
HOLE_PITCH_RADIUS = 30
RIB_WIDTH = 5
RIB_THICKNESS = 3
RIB_HEIGHT = FLANGE_THICKNESS
CHAMFER_DISTANCE = 1.0
BOSS_RADIUS = 8
BOSS_HEIGHT = 4
HOLE_COUNT = 4
RIB_COUNT = 4

flange = s3d.at(s3d.cylinder("ParametricFlange", OUTER_RADIUS * 2, FLANGE_THICKNESS), z=BOSS_HEIGHT)
s3d.hole(flange, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PITCH_RADIUS))
pocket_tool = s3d.cylinder("pocket_tool", POCKET_RADIUS * 2, POCKET_DEPTH + FLANGE_THICKNESS)
s3d.cut(flange, s3d.at(pocket_tool, z=BOSS_HEIGHT + FLANGE_THICKNESS - POCKET_DEPTH))
s3d.chamfer(flange, CHAMFER_DISTANCE, angle=10)
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(rib, z=BOSS_HEIGHT + FLANGE_THICKNESS / 2, on=s3d.ring(RIB_COUNT, OUTER_RADIUS - RIB_WIDTH / 2))
s3d.join(flange, ribs)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(flange, boss)