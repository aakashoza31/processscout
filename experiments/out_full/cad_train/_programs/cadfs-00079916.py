import sand3d as s3d

BODY_RADIUS = 10.16
BODY_HALF_DEPTH = 7.366
PIN_RADIUS = 0.635
PIN_HALF_DEPTH = 11.39

body = s3d.transform(s3d.cylinder("body", 2 * BODY_RADIUS, 2 * BODY_HALF_DEPTH), x=-BODY_HALF_DEPTH, z=BODY_RADIUS, ry=90)
pin = s3d.transform(s3d.cylinder("pin", 2 * PIN_RADIUS, 2 * PIN_HALF_DEPTH), x=-PIN_HALF_DEPTH, z=BODY_RADIUS, ry=90)
s3d.join(body, pin)