import sand3d as s3d

TOTAL_LENGTH = 80.0
RECT_WIDTH = 30.0
RECT_HEIGHT = 20.0
CIRCLE_DIAMETER = 25.0
FILLET_RADIUS = 2.0

base = s3d.at(s3d.rect(RECT_WIDTH - 2 * FILLET_RADIUS, RECT_HEIGHT - 2 * FILLET_RADIUS), z=0)
shoulder = s3d.at(s3d.rect(RECT_WIDTH, RECT_HEIGHT), z=FILLET_RADIUS)
top = s3d.at(s3d.circle(CIRCLE_DIAMETER), z=TOTAL_LENGTH)
loft = s3d.loft("Loft", base, shoulder, top, follow=True)