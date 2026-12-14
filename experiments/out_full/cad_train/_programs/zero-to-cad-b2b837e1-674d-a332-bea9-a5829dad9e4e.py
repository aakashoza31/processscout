import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_LENGTH = 55.0
SHAFT_BORE_RADIUS = 6.0
KNURL_HEIGHT = 2.0
KNURL_PITCH = 5.0
KNURL_COUNT = 20
CHAMFER_SIZE = 1.0

body = s3d.cylinder("Knob", 2 * KNOB_RADIUS, KNOB_LENGTH)
s3d.hole(body, 2 * SHAFT_BORE_RADIUS)
ridge = s3d.box("ridge", KNURL_PITCH, KNURL_HEIGHT, KNURL_HEIGHT)
ridges = s3d.at(ridge, on=s3d.ring(KNURL_COUNT, KNOB_RADIUS))
s3d.join(body, ridges)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")