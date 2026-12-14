import sand3d as s3d

OUTER_RADIUS = 13.5
BASE_HEIGHT = 3.0
OUTER_BEVEL = 0.508
CENTER_HOLE_RADIUS = 2.13
CENTER_RING_RADIUS = 3.05
CENTER_RING_HEIGHT = 0.508
RECESS_RADIUS = 12.25
RECESS_DEPTH = 0.5
LETTER_HEIGHT = 0.508
ENGRAVING_DEPTH = 0.127
EMBLEM_WIDTH = 2.8
EMBLEM_HEIGHT = 2.0
EMBLEM_X = 5.0
EMBLEM_Y = -4.0
STROKE_WIDTH = 0.18
STROKE_LENGTH = 2.2

body = s3d.cylinder("Body", OUTER_RADIUS * 2, BASE_HEIGHT)
s3d.chamfer(body, OUTER_BEVEL)
s3d.hole(body, CENTER_HOLE_RADIUS * 2)
s3d.pocket(body, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH, on=body.face("top"))
ring = s3d.tube("Central raised ring", CENTER_RING_RADIUS * 2, CENTER_HOLE_RADIUS * 2, CENTER_RING_HEIGHT)
ring = s3d.at(ring, z=BASE_HEIGHT - RECESS_DEPTH)
s3d.join(body, ring)

marking = s3d.extrude("2017 marking", s3d.text("2017", 3.0), LETTER_HEIGHT)
marking = s3d.at(marking, x=-3.1, y=6.8, z=BASE_HEIGHT - RECESS_DEPTH, rz=10)
s3d.join(body, marking)
marking = s3d.extrude("W marking", s3d.text("W", 2.3), LETTER_HEIGHT)
marking = s3d.at(marking, x=0.0, y=-7.8, z=BASE_HEIGHT - RECESS_DEPTH)
s3d.join(body, marking)
marking = s3d.extrude("1C marking", s3d.text("1C", 1.25), LETTER_HEIGHT)
marking = s3d.at(marking, x=5.1, y=5.0, z=BASE_HEIGHT - RECESS_DEPTH, rz=-28)
s3d.join(body, marking)

floor = s3d.Frame((EMBLEM_X, EMBLEM_Y, BASE_HEIGHT - RECESS_DEPTH))
s3d.pocket(body, s3d.rect(EMBLEM_WIDTH, EMBLEM_HEIGHT), depth=ENGRAVING_DEPTH, on=floor)
stroke = s3d.extrude("Diagonal stroke", s3d.rect(STROKE_LENGTH, STROKE_WIDTH), LETTER_HEIGHT)
stroke = s3d.at(stroke, x=EMBLEM_X, y=EMBLEM_Y, z=BASE_HEIGHT - RECESS_DEPTH, rz=35)
s3d.join(body, stroke)