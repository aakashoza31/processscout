import sand3d as s3d

DIAMETER = 53.8
HEIGHT = 34
HOLE_DIAMETER = 16
EDGE_RADIUS = 5
GROOVE_DIAMETER = 5.5
CUTTER_OVERHANG = 1
GROOVE_INSET = GROOVE_DIAMETER / 4

body = s3d.cylinder("body", DIAMETER, HEIGHT)
s3d.fillet(body, EDGE_RADIUS, edges="top bottom")
s3d.hole(body, HOLE_DIAMETER)
grooves = s3d.at(s3d.cylinder("groove", GROOVE_DIAMETER, HEIGHT + 2 * CUTTER_OVERHANG), on=s3d.ring(2, DIAMETER / 2 - GROOVE_INSET, start=0, angle=180), z=-CUTTER_OVERHANG)
s3d.cut(body, grooves)
