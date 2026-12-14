import sand3d as s3d

OUTER_RADIUS = 45
INNER_RADIUS = 25
RING_THICKNESS = 10
CENTRAL_HOLE_DIAMETER = 8
CENTRAL_HOLE_DEPTH = 6
THROUGH_HOLE_DIAMETER = 4
THROUGH_HOLE_COUNT = 6
CHAMFER_SIZE = 0.5
BOSS_CYL_RADIUS = 5
BOSS_OVERLAP = 1
BOSS_HEIGHT = 4

hole_radius = (INNER_RADIUS + OUTER_RADIUS) / 2
boss_center_distance = OUTER_RADIUS - BOSS_CYL_RADIUS + BOSS_OVERLAP

result = s3d.cylinder("Result", OUTER_RADIUS * 2, RING_THICKNESS)
s3d.hole(result, CENTRAL_HOLE_DIAMETER, depth=CENTRAL_HOLE_DEPTH, on=result.face("top"))
s3d.hole(result, THROUGH_HOLE_DIAMETER, on=s3d.ring(THROUGH_HOLE_COUNT, hole_radius))
boss = s3d.at(s3d.cylinder("Boss", BOSS_CYL_RADIUS * 2, BOSS_HEIGHT), x=boss_center_distance)
s3d.join(result, boss)
s3d.chamfer(result, CHAMFER_SIZE, edges="top")