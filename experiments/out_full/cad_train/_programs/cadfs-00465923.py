import sand3d as s3d

OUTER_RADIUS = 184.15
BODY_DEPTH = 177.8
OUTER_FILLET_RADIUS = 25.4
COUNTERBORE_RADIUS = 76.2
COUNTERBORE_DEPTH = 25.4
THROUGH_HOLE_RADIUS = 12.7
BOSS_RADIUS = 7.9375
BOSS_DEPTH = 127.0

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_DEPTH)
body = s3d.fillet(body, OUTER_FILLET_RADIUS, edges=["top", "bottom"])
s3d.hole(body, 2 * THROUGH_HOLE_RADIUS)
s3d.hole(body, 2 * THROUGH_HOLE_RADIUS, cbore=(2 * COUNTERBORE_RADIUS, COUNTERBORE_DEPTH + OUTER_FILLET_RADIUS), on=body.face("top"))
s3d.hole(body, 2 * THROUGH_HOLE_RADIUS, cbore=(2 * COUNTERBORE_RADIUS, COUNTERBORE_DEPTH + OUTER_FILLET_RADIUS), on=body.face("bottom"))
boss = s3d.at(s3d.cylinder("Internal boss", 2 * BOSS_RADIUS, BOSS_DEPTH), z=(BODY_DEPTH - BOSS_DEPTH) / 2)
s3d.join(body, boss)