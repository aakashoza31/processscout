import sand3d as s3d

LENGTH = 10
WIDTH = 10
HEIGHT = 5
FILLET_RADIUS = 1
BEVEL_SEGMENTS = 8

lever = s3d.box("lever", LENGTH, WIDTH, HEIGHT)
s3d.fillet(lever, FILLET_RADIUS, edges="bottom")