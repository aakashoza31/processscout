import sand3d as s3d

WIDTH = 500.0
HEIGHT = 410.0
THICKNESS = 6.35
INNER_MARGIN = THICKNESS
OUTER_CORNER_RADIUS = 106.35
INNER_CORNER_RADIUS = 100.0

frame = s3d.extrude("Rounded frame", s3d.rect(WIDTH, HEIGHT, r=OUTER_CORNER_RADIUS), THICKNESS)
opening = s3d.extrude("Opening", s3d.rect(WIDTH - 2 * INNER_MARGIN, HEIGHT - 2 * INNER_MARGIN, r=INNER_CORNER_RADIUS), THICKNESS)
s3d.cut(frame, opening)
s3d.at(frame, rx=90, y=THICKNESS / 2, z=HEIGHT / 2)
