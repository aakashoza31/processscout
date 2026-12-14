import sand3d as s3d

HALF_WIDTH = 20
WIDTH = 2 * HALF_WIDTH
NOTCH_RADIUS = 8
EXTRUSION_DEPTH = 350

part = s3d.extrude("Extruded notched square", s3d.rect(WIDTH, WIDTH), EXTRUSION_DEPTH)
s3d.hole(part, 2 * NOTCH_RADIUS, on=s3d.ring(4, HALF_WIDTH, start=90))