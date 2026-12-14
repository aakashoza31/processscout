import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
WASHER_THICKNESS = 8.0
CHAMFER_SIZE = 1.5
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 2.0
RELIEF_WIDTH = 10.0
RELIEF_DEPTH = 2.0
VENT_HOLE_DIAMETER = 4.0
VENT_HOLE_COUNT = 8
VENT_HOLE_RADIUS = OUTER_DIAMETER / 2 - 10.0

base = s3d.extrude("Washer", s3d.circle(OUTER_DIAMETER), WASHER_THICKNESS)
s3d.hole(base, INNER_DIAMETER)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
boss_bottom = WASHER_THICKNESS - WASHER_THICKNESS / 2 + BOSS_HEIGHT / 2
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=boss_bottom)
s3d.join(base, boss)
relief_center_x = OUTER_DIAMETER / 2 - RELIEF_WIDTH / 2
slot = s3d.at(s3d.box("Relief", RELIEF_WIDTH, RELIEF_DEPTH, WASHER_THICKNESS + 2 * CHAMFER_SIZE), x=relief_center_x, z=-CHAMFER_SIZE)
s3d.cut(base, slot)
s3d.hole(base, VENT_HOLE_DIAMETER)