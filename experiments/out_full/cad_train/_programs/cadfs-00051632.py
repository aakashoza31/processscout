import sand3d as s3d

OUTER_DIAMETER = 76.2
OVERALL_LENGTH = 101.6
INNER_RADIUS = 35.15
INNER_BORE_DEPTH = 95.25
FRONT_FILLET_RADIUS = 10.16
PILOT_RADIUS = 2.61
PILOT_DEPTH = 25.4

body = s3d.cylinder("Body", OUTER_DIAMETER, OVERALL_LENGTH)
s3d.fillet(body, FRONT_FILLET_RADIUS, edges="bottom")
s3d.hole(body, INNER_RADIUS * 2, depth=INNER_BORE_DEPTH, on=body.face("top"))
s3d.hole(body, PILOT_RADIUS * 2, depth=PILOT_DEPTH, on=body.face("bottom"))