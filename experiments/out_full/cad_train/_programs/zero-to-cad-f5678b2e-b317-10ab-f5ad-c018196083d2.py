import sand3d as s3d

CAP_OUTER_RADIUS = 40.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 2.0
BOSS_RADIUS = 12.0
BOSS_DEPTH = 8.0
BOSS_HOLE_DIA = 4.0
FILLET_RADIUS = 0.8
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_DEPTH = 1.0
RIB_SPACING_ANGLE = 30.0

cap = s3d.cylinder("cap", 2 * CAP_OUTER_RADIUS, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", 2 * (CAP_OUTER_RADIUS - WALL_THICKNESS), CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
s3d.pocket(cap, s3d.circle(2 * BOSS_RADIUS), depth=BOSS_DEPTH, on=cap.face("top"))
s3d.hole(cap, BOSS_HOLE_DIA)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.ring(12, CAP_OUTER_RADIUS - WALL_THICKNESS / 2 - RIB_DEPTH / 2))
s3d.join(cap, ribs)
