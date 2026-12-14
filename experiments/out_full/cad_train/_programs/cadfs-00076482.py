import sand3d as s3d

OUTER_WIDTH = 812.8
OUTER_HEIGHT = 622.3
BORDER = 19.05
EXTRUSION_DEPTH = 127.0

inner_width = OUTER_WIDTH - 2 * BORDER
inner_height = OUTER_HEIGHT - 2 * BORDER
bottom = s3d.extrude("bottom", s3d.rect(OUTER_WIDTH, BORDER), EXTRUSION_DEPTH)
top = s3d.at(s3d.extrude("top", s3d.rect(OUTER_WIDTH, BORDER), EXTRUSION_DEPTH), y=OUTER_HEIGHT / 2 - BORDER / 2)
left = s3d.at(s3d.extrude("left", s3d.rect(BORDER, inner_height), EXTRUSION_DEPTH), x=-OUTER_WIDTH / 2 + BORDER / 2)
right = s3d.at(s3d.extrude("right", s3d.rect(BORDER, inner_height), EXTRUSION_DEPTH), x=OUTER_WIDTH / 2 - BORDER / 2)
frame = s3d.at(bottom, y=-OUTER_HEIGHT / 2 + BORDER / 2)
s3d.join(frame, top, left, right)