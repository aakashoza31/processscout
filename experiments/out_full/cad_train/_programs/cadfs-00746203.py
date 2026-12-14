import sand3d as s3d

HALF_WIDTH = 319.0875
HALF_DEPTH = 384.175
EXTRUSION_OFFSET = 25.4
BODY_HEIGHT = 1327.15
TEXT_HEIGHT = 25.4
TEXT_SIZE = 48.0

body = s3d.at(s3d.box("ChillerBody", 2 * HALF_WIDTH, 2 * HALF_DEPTH, BODY_HEIGHT), z=EXTRUSION_OFFSET)
label = s3d.at(s3d.extrude("ChillerLabel", s3d.text("10kW Chiller\n", TEXT_SIZE), TEXT_HEIGHT), z=EXTRUSION_OFFSET + BODY_HEIGHT - 0.01)
s3d.join(body, label)