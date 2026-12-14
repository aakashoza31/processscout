import sand3d as s3d

OUTER_RADIUS = 40
PULLEY_THICKNESS = 12
SHAFT_BORE_DIAMETER = 8
BEARING_SEAT_RADIUS = 15
BEARING_SEAT_DEPTH = 4
KEY_WIDTH = 6
KEY_DEPTH = 3
KEY_LENGTH = BEARING_SEAT_RADIUS * 2

pulley = s3d.cylinder("Pulley", OUTER_RADIUS * 2, PULLEY_THICKNESS)
s3d.hole(pulley, SHAFT_BORE_DIAMETER)
s3d.pocket(pulley, s3d.circle(BEARING_SEAT_RADIUS * 2), depth=BEARING_SEAT_DEPTH, on=pulley.face("bottom"))
s3d.pocket(pulley, s3d.rect(KEY_WIDTH, KEY_LENGTH), depth=KEY_DEPTH, on=s3d.Frame((0, 0, BEARING_SEAT_DEPTH)))