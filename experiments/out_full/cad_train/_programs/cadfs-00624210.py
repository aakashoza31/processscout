import sand3d as s3d

WIDTH = 406.4
HEIGHT = 711.2
DEPTH = 50.8
RAIL_WIDTH = 50.8
EDGE_RADIUS = 5.08

frame = s3d.extrude("Rectangular frame", s3d.rect(WIDTH, HEIGHT), DEPTH, both=True)
frame = s3d.at(frame, rx=90, z=HEIGHT / 2)
opening = s3d.extrude("Opening tool", s3d.rect(WIDTH - 2 * RAIL_WIDTH, HEIGHT - 2 * RAIL_WIDTH), DEPTH + 2, both=True)
opening = s3d.at(opening, rx=90, z=HEIGHT / 2)
s3d.cut(frame, opening)
s3d.fillet(frame, EDGE_RADIUS, edges="all")
