import sand3d as s3d

OVERALL_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 4.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 10.0
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_HEIGHT = 12.0
VENT_SLOT_DEPTH = 6.0
VENT_COUNT = 12
CHAMFER_SIZE = 1.0

cap = s3d.cylinder("Cap", OVERALL_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Interior cavity", OVERALL_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
vent_tool = s3d.box("Vent tool", VENT_SLOT_DEPTH + WALL_THICKNESS, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT)
vents = s3d.at(vent_tool, on=s3d.ring(VENT_COUNT, OVERALL_DIAMETER / 2 - WALL_THICKNESS / 2), z=CAP_HEIGHT / 2 - VENT_SLOT_HEIGHT / 2)
s3d.cut(cap, vents)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=CAP_HEIGHT - BOSS_HEIGHT)
s3d.join(cap, boss)
s3d.chamfer(cap, CHAMFER_SIZE, angle=30)
