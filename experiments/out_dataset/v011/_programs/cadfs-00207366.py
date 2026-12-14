import sand3d as s3d

HALF_WIDTH = 9
TOP_Y = 12.13
BOTTOM_Y = -16.87
EXTRUSION_DEPTH = 18
EXTRUSION_OFFSET = 25
HOLE_RADIUS = 3.4 / 2

body = s3d.extrude("Body", s3d.rect(2 * HALF_WIDTH, TOP_Y - BOTTOM_Y), EXTRUSION_DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(-5, -13.87 - (TOP_Y + BOTTOM_Y) / 2), (5, -13.86 - (TOP_Y + BOTTOM_Y) / 2)])