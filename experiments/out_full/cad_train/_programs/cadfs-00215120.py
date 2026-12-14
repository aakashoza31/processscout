import sand3d as s3d

MAJOR_RADIUS = 54.16
MINOR_RADIUS = 21.27
DEPTH = 146.304
WALL_THICKNESS = 2.54
SEGMENT_COUNT = 128

body = s3d.extrude("ShelledEllipse", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), DEPTH)
s3d.shell(body, WALL_THICKNESS, open="bottom")