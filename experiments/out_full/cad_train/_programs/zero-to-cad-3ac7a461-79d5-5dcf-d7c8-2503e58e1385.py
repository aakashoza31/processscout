import sand3d as s3d
KNOB_RADIUS = 30.0
KNOB_HEIGHT = 15.0
SHAFT_RADIUS = 10.0
SHAFT_HEIGHT = 8.0
SET_SCREW_RADIUS = 2.0
SET_SCREW_DEPTH = 3.0
FINGER_PROTRUSION_WIDTH = 12.0
FINGER_PROTRUSION_HEIGHT = 6.0
FINGER_PROTRUSION_DEPTH = 4.0
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 0.5
OVERLAP = 2.0

knob = s3d.cylinder("knob_body", 2 * KNOB_RADIUS, KNOB_HEIGHT)
extension = s3d.at(s3d.box("base_extension", KNOB_RADIUS * 0.4, KNOB_RADIUS * 0.2, KNOB_HEIGHT), x=KNOB_RADIUS)
s3d.join(knob, extension)
shaft = s3d.at(s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.join(knob, shaft)
finger = s3d.at(s3d.box("finger_protrusion", FINGER_PROTRUSION_WIDTH, FINGER_PROTRUSION_HEIGHT, FINGER_PROTRUSION_DEPTH), x=KNOB_RADIUS + FINGER_PROTRUSION_WIDTH / 2 - OVERLAP, z=KNOB_HEIGHT / 2 - FINGER_PROTRUSION_DEPTH / 2)
s3d.join(knob, finger)
s3d.hole(knob, 2 * SET_SCREW_RADIUS, depth=SET_SCREW_DEPTH, on=knob.face("top"))
s3d.chamfer(knob, CHAMFER_DISTANCE, angle=45)