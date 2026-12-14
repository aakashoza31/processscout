import sand3d as s3d

CAP_OUTER_RADIUS = 40.0
CAP_HEIGHT = 30.0
CAP_THICKNESS = 3.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 15.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = 28.0
HOLE_COUNT = 6
CAVITY_RADIUS = CAP_OUTER_RADIUS - CAP_THICKNESS
CAVITY_HEIGHT = CAP_HEIGHT - 2 * CAP_THICKNESS

cap = s3d.cylinder("Cap", 2 * CAP_OUTER_RADIUS, CAP_HEIGHT)
s3d.chamfer(cap, CHAMFER_DISTANCE, edges="top bottom")
cavity = s3d.cylinder("Cavity", 2 * CAVITY_RADIUS, CAVITY_HEIGHT)
cavity = s3d.at(cavity, z=CAP_THICKNESS)
s3d.fillet(cavity, FILLET_RADIUS, edges="top")
s3d.cut(cap, cavity)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, z=CAP_THICKNESS)
s3d.join(cap, boss)
s3d.hole(cap, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS).move(z=CAP_HEIGHT), depth=CAP_HEIGHT)
