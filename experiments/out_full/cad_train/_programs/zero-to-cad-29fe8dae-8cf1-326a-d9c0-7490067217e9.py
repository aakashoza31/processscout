import sand3d as s3d

BODY_RADIUS = 30
BODY_HEIGHT = 60
RECT_WIDTH = 2 * BODY_RADIUS
RECT_HEIGHT = BODY_HEIGHT * 0.6

rectangle = s3d.box("Rectangle", RECT_WIDTH, RECT_HEIGHT, BODY_HEIGHT)
circle = s3d.cylinder("Circle", 2 * BODY_RADIUS, BODY_HEIGHT)
s3d.join(rectangle, circle)
