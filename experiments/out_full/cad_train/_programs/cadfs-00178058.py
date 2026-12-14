import sand3d as s3d

MAJOR_RADIUS = 50
MINOR_RADIUS = 12.5
EXTRUSION_DEPTH = 20
HOLE_RADIUS = 10
ELLIPSE_SEGMENTS = 256

horizontal = s3d.extrude("Horizontal ellipse", s3d.ellipse(MAJOR_RADIUS * 2, MINOR_RADIUS * 2), EXTRUSION_DEPTH)
vertical = s3d.extrude("Vertical ellipse", s3d.ellipse(MINOR_RADIUS * 2, MAJOR_RADIUS * 2), EXTRUSION_DEPTH)
s3d.join(horizontal, vertical)
s3d.hole(horizontal, HOLE_RADIUS * 2)
