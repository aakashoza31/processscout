import sand3d as s3d
OUTER_DIAMETER = 80
CAP_HEIGHT = 20
WALL_THICKNESS = 5
BOSS_DIAMETER = 30
BOSS_HEIGHT = 10
THROUGH_HOLE_DIAMETER = 12
BOSS_COUNTERHOLE_DIAMETER = 6
BOSS_COUNTERHOLE_DEPTH = 6
SLOT_WIDTH = 6
SLOT_LENGTH = 15
SLOT_COUNT = 4
VENT_HOLE_DIAMETER = 4
VENT_ROWS = 3
VENT_COLS = 5
VENT_SPACING = 12
CHAMFER_DISTANCE = 2
OUTER_RADIUS = OUTER_DIAMETER / 2
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
SLOT_DEPTH = CAP_HEIGHT / 2

base = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top", angle=30)
cavity = s3d.at(s3d.cylinder("Cavity cutter", INNER_RADIUS * 2, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(base, cavity)
slot_radius = INNER_RADIUS - SLOT_WIDTH / 2
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + WALL_THICKNESS)
slot_a = s3d.at(s3d.copy(slot), x=slot_radius, z=CAP_HEIGHT - SLOT_DEPTH - WALL_THICKNESS / 2)
slot_b = s3d.at(s3d.copy(slot), x=slot_radius * 0.866, y=slot_radius / 2, z=CAP_HEIGHT - SLOT_DEPTH - WALL_THICKNESS / 2, rz=30)
slot_c = s3d.at(s3d.copy(slot), y=slot_radius, z=CAP_HEIGHT - SLOT_DEPTH - WALL_THICKNESS / 2, rz=60)
slot_d = s3d.at(slot, z=CAP_HEIGHT - SLOT_DEPTH - WALL_THICKNESS / 2, rz=90)
s3d.cut(base, slot_a, slot_b, slot_c, slot_d)
s3d.hole(base, VENT_HOLE_DIAMETER, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=WALL_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, THROUGH_HOLE_DIAMETER)
