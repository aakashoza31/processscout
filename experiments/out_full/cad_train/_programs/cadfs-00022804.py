import sand3d as s3d

OUTER_RADIUS = 15.0
PLATE_RADIUS = 13.0
PLATE_THICKNESS = 6.0
RECESS_DEPTH = 2.0
CENTER_BOSS_RADIUS = 4.0
CENTER_HOLE_RADIUS = 1.5
BOLT_HOLE_RADIUS = 2.58
BOLT_CIRCLE_RADIUS = 9.13
BOLT_HOLE_COUNT = 4

body = s3d.cylinder("body", OUTER_RADIUS * 2, PLATE_THICKNESS)
recess = s3d.extrude("recess", s3d.circle(PLATE_RADIUS * 2), RECESS_DEPTH)
recess = s3d.at(recess, z=PLATE_THICKNESS - RECESS_DEPTH)
s3d.cut(body, recess)
boss = s3d.cylinder("boss", CENTER_BOSS_RADIUS * 2, RECESS_DEPTH)
boss = s3d.at(boss, z=PLATE_THICKNESS - RECESS_DEPTH)
s3d.join(body, boss)
s3d.hole(body, CENTER_HOLE_RADIUS * 2)
s3d.hole(body, BOLT_HOLE_RADIUS * 2, on=s3d.ring(BOLT_HOLE_COUNT, BOLT_CIRCLE_RADIUS))