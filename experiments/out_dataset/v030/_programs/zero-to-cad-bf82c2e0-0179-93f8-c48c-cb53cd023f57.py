import sand3d as s3d

LENGTH = 80.0
OUTER_RADIUS = 20.0
INNER_RADIUS = 13.0
WEB_FILLET = 3.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_COUNT = 4
HOLE_OFFSET = 10.0
WEB_THICKNESS = OUTER_RADIUS - INNER_RADIUS

body = s3d.tube("Tube", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, LENGTH)
s3d.fillet(body, WEB_FILLET, edges=["top", "bottom"])
hole_plane = s3d.Frame((OUTER_RADIUS, 0, HOLE_OFFSET), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=hole_plane))