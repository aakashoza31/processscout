import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
FLANGE_OUTER_RADIUS = 55.0
THICKNESS = 8.0
VENT_COUNT = 12
VENT_HEIGHT = 10.0
FILLET_RADIUS = 2.0
HOLE_DIA = 5.0
HOLE_OFFSET_RADIUS = 50.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 2.0

part = s3d.cylinder("Part", FLANGE_OUTER_RADIUS * 2, THICKNESS)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(part, boss)
s3d.hole(part, HOLE_DIA, on=s3d.ring(4, HOLE_OFFSET_RADIUS))
vent = s3d.extrude("vent", s3d.poly([(INNER_RADIUS, 0), (OUTER_RADIUS, -VENT_HEIGHT / 2), (OUTER_RADIUS, VENT_HEIGHT / 2)]), THICKNESS)
s3d.cut(part, vent)