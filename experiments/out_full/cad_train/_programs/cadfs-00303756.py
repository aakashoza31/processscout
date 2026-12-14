import sand3d as s3d

WIDTH = 67.0
HEIGHT = 138.0
THICKNESS = 6.9
CORNER_RADIUS = 5.0
EDGE_RADIUS = 0.25

panel = s3d.extrude("Panel", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS, both=True)
s3d.fillet(panel, EDGE_RADIUS, edges="all")
s3d.at(panel, z=THICKNESS / 2)