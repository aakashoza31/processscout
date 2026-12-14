import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_HEIGHT = 20.0
SHOULDER_HEIGHT = 5.0
SHOULDER_RADIUS = 40.0
CLEARANCE_DIAMETER = 8.0
RIDGE_WIDTH = 6.0
RIDGE_LENGTH = 15.0
RIDGE_HEIGHT = 3.0
CHAMFER_DISTANCE = 0.5

body = s3d.cylinder("knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
shoulder = s3d.at(s3d.cylinder("shoulder", 2 * SHOULDER_RADIUS, SHOULDER_HEIGHT), z=KNOB_HEIGHT)
s3d.join(body, shoulder)
ridge = s3d.at(s3d.box("ridge", RIDGE_WIDTH, RIDGE_LENGTH, RIDGE_HEIGHT), x=SHOULDER_RADIUS, z=KNOB_HEIGHT + SHOULDER_HEIGHT)
s3d.join(body, ridge)
s3d.hole(body, CLEARANCE_DIAMETER)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")