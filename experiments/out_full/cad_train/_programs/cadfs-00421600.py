import sand3d as s3d
import math
OUTER_RADIUS = 50.0
EXTRUSION_DEPTH = 25.0
OUTER_FILLET_RADIUS = 5.0
CENTER_HOLE_RADIUS = 5.0
OFFSET_HOLE_X = -10.34
OFFSET_HOLE_Y = 29.1
OFFSET_HOLE_RADIUS = 7.5
part = s3d.cylinder("Filleted disk", 2 * OUTER_RADIUS, EXTRUSION_DEPTH)
s3d.fillet(part, OUTER_FILLET_RADIUS, edges=["top", "bottom"])
s3d.hole(part, 2 * CENTER_HOLE_RADIUS)
s3d.hole(part, 2 * OFFSET_HOLE_RADIUS, on=(OFFSET_HOLE_X, OFFSET_HOLE_Y))