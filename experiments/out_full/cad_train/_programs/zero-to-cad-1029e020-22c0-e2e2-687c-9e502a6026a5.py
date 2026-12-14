import sand3d as s3d

OUTER_RADIUS = 30.0
KNOB_HEIGHT = 12.0
GRIP_SLOT_WIDTH = 4.0
GRIP_SLOT_LENGTH = 20.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 8.0
POST_RADIUS = 5.0
POST_HEIGHT = 20.0
SCREW_HOLE_RADIUS = 2.0
SCREW_CIRCLE_RADIUS = 18.0
SCREW_HOLE_DEPTH = 10.0
INNER_FILLET = 0.5

base = s3d.extrude("parametric_knob", s3d.circle(OUTER_RADIUS * 2), KNOB_HEIGHT)
slots = s3d.extrude("grip slots", s3d.rect(GRIP_SLOT_LENGTH, GRIP_SLOT_WIDTH), KNOB_HEIGHT)
s3d.cut(base, s3d.at(slots, y=OUTER_RADIUS / 2), s3d.at(s3d.copy(slots), y=-OUTER_RADIUS / 2))
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=KNOB_HEIGHT)
post = s3d.at(s3d.cylinder("post", POST_RADIUS * 2, POST_HEIGHT), z=KNOB_HEIGHT + BOSS_HEIGHT)
s3d.join(base, boss, post)
s3d.hole(base, SCREW_HOLE_RADIUS * 2, depth=SCREW_HOLE_DEPTH, on=s3d.ring(4, SCREW_CIRCLE_RADIUS).move(z=KNOB_HEIGHT + BOSS_HEIGHT))
s3d.chamfer(base, INNER_FILLET, angle=30)