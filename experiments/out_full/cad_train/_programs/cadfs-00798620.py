import sand3d as s3d

TRIANGLE_HALF_WIDTH = 31.75
TRIANGLE_RADIUS = 36.66
TRIANGLE_BOTTOM_Y = -18.33
BODY_DEPTH = 101.6
EXTRUSION_OFFSET = 25.4
PIN_DEPTH = 120.65
PIN_RADIUS = 4.7625

body_profile = s3d.poly([(0, TRIANGLE_RADIUS), (TRIANGLE_HALF_WIDTH, TRIANGLE_BOTTOM_Y), (-TRIANGLE_HALF_WIDTH, TRIANGLE_BOTTOM_Y)])
body = s3d.extrude("triangular prism", body_profile, BODY_DEPTH)
pin = s3d.at(s3d.cylinder("circular extrusion", 2 * PIN_RADIUS, PIN_DEPTH), z=EXTRUSION_OFFSET)
pin = s3d.at(pin, z=0)
s3d.join(body, pin)