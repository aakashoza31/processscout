import sand3d as s3d

OUTER_DIAMETER = 70
KNOB_HEIGHT = 30
WALL_THICKNESS = 2
BOSS_DIAMETER = 30
BOSS_HEIGHT = 10
RIB_COUNT = 6
RIB_RADIUS = 1.5
CABLE_HOLE_DIAMETER = 5
CHAMFER_SIZE = 0.8
TOP_CLEARANCE = 2

shell = s3d.cylinder("Knob", OUTER_DIAMETER, KNOB_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, KNOB_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(shell, cavity)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(shell, boss)
ribs = s3d.at(s3d.cylinder("Rib", 2 * RIB_RADIUS, KNOB_HEIGHT - TOP_CLEARANCE), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - WALL_THICKNESS - RIB_RADIUS + 0.02))
s3d.join(shell, ribs)
s3d.hole(shell, CABLE_HOLE_DIAMETER)
s3d.chamfer(shell, CHAMFER_SIZE, angle=30)