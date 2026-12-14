import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_HEIGHT = 30.0
RAIL_WIDTH = 20.0
WALL_THICKNESS = 2.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 15.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_HEIGHT = 10.0
VENT_SLOT_SPACING = 12.0
VENT_SLOT_COUNT = 5
CHAMFER_SIZE = 0.5

rail = s3d.box("rail", RAIL_WIDTH, RAIL_HEIGHT, RAIL_LENGTH)
cavity = s3d.box("cavity", RAIL_WIDTH + 2 * WALL_THICKNESS, RAIL_WIDTH - 2 * WALL_THICKNESS, RAIL_HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, x=WALL_THICKNESS / 2, z=WALL_THICKNESS)
s3d.cut(rail, cavity)
boss_y = RAIL_HEIGHT / 2 - WALL_THICKNESS - BOSS_HEIGHT / 2
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, y=boss_y)
s3d.join(rail, boss)
vent_cut_depth = 2 * WALL_THICKNESS
vent = s3d.box("vent cutter", vent_cut_depth, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT)
vents = s3d.at(vent, x=-RAIL_WIDTH / 2 + vent_cut_depth / 2, z=RAIL_LENGTH / 2, on=s3d.grid(1, VENT_SLOT_COUNT, VENT_SLOT_SPACING))
s3d.cut(rail, vents)
s3d.chamfer(rail, CHAMFER_SIZE, angle=30)