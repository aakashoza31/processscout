import sand3d as s3d

OUTER_WIDTH = 51.6
OUTER_HEIGHT = 25.6
INNER_WIDTH = 50.8
INNER_HEIGHT = 24.8
OUTER_CORNER_RADIUS = 4.4
INNER_CORNER_RADIUS = 4.0
WALL_HEIGHT = 6.0
CORNER_SEGMENTS = 16

outer = s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_CORNER_RADIUS)
inner = s3d.rect(INNER_WIDTH, INNER_HEIGHT, r=INNER_CORNER_RADIUS)
frame = s3d.extrude("Rounded rectangular frame", outer, WALL_HEIGHT)
s3d.cut(frame, s3d.extrude("Opening", inner, WALL_HEIGHT))