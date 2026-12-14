import sand3d as s3d

SPACER_RADIUS = 20.0
BOSS_RADIUS = 30.0
TOTAL_HEIGHT = 50.0
BOSS_HEIGHT = 20.0
TOP_FILLET = 5.0
CHAMFER = 1.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 5
HOLE_RADIUS_OFFSET = 25.0

boss_bottom = (TOTAL_HEIGHT - BOSS_HEIGHT) / 2
boss_top = boss_bottom + BOSS_HEIGHT
body = s3d.revolve("TurnedBody", [
    (0, 0),
    (SPACER_RADIUS - CHAMFER, 0),
    (SPACER_RADIUS, CHAMFER),
    (SPACER_RADIUS, boss_bottom),
    (BOSS_RADIUS, boss_bottom),
    (BOSS_RADIUS, boss_top),
    (SPACER_RADIUS, boss_top),
    (SPACER_RADIUS, TOTAL_HEIGHT - TOP_FILLET),
    s3d.arc(center=(SPACER_RADIUS - TOP_FILLET, TOTAL_HEIGHT - TOP_FILLET), r=TOP_FILLET, start=0, end=90),
    (0, TOTAL_HEIGHT),
])
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS_OFFSET))