import sand3d as s3d

HALF_WIDTH = 6.35
HALF_HEIGHT = 6.46
WIDTH = 2 * HALF_WIDTH
HEIGHT = 2 * HALF_HEIGHT
EXTRUSION_DEPTH = 12.7
HOLE_RADIUS = 4.7625

body = s3d.box("Extruded rectangular body", WIDTH, EXTRUSION_DEPTH, HEIGHT)
hole_frame = s3d.Frame((0, 0, HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(body, 2 * HOLE_RADIUS, depth=EXTRUSION_DEPTH, on=hole_frame)