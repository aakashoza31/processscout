import sand3d as s3d
OUTER_DIAMETER = 44.5
INNER_DIAMETER = 23.5
WASHER_THICKNESS = 1
EDGE_FILLET_RADIUS = 0.5
TEXT_HEIGHT = 1
TEXT_SIZE = 4.5
TEXT_PENETRATION = 0.2
TEXT_X = 13
TEXT_Y = -3
TEXT_ROTATION = 0
washer = s3d.extrude("Washer", s3d.circle(OUTER_DIAMETER), WASHER_THICKNESS)
s3d.hole(washer, INNER_DIAMETER)
s3d.fillet(washer, EDGE_FILLET_RADIUS, edges="top bottom")
lettering = s3d.at(s3d.extrude("3mm lettering", s3d.text("3mm", TEXT_SIZE), TEXT_HEIGHT), x=TEXT_X, y=TEXT_Y, z=WASHER_THICKNESS-TEXT_PENETRATION, rz=TEXT_ROTATION)
s3d.join(washer, lettering)