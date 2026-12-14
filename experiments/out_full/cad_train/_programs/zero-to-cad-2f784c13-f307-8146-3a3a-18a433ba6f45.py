import sand3d as s3d

SHAFT_DIAMETER = 12.0
SHAFT_LENGTH = 30.0
KNOB_DIAMETER = 30.0
KNOB_THICKNESS = 5.0
KNURL_CYLINDER_DIA = 2.0
KNURL_DEPTH = 1.0
KNURL_COUNT = 12

upright_height = KNOB_THICKNESS + SHAFT_LENGTH
rib_center_radius = SHAFT_DIAMETER / 2 + KNURL_DEPTH / 2
knob = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_THICKNESS)
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_DIAMETER, upright_height), z=0)
ribs = s3d.at(s3d.cylinder("Knurl", KNURL_CYLINDER_DIA, upright_height), on=s3d.ring(KNURL_COUNT, rib_center_radius))
s3d.join(knob, shaft, ribs)