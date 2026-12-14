import sand3d as s3d

GEAR_RADIUS = 40.0
GEAR_WIDTH = 15.0
STEP_RADIUS = 45.0
STEP_HEIGHT = 5.0
TEETH_COUNT = 24
TOOTH_WIDTH = 3.0
TOOTH_DEPTH = 5.0
TOOTH_HEIGHT = 3.0
PROTRUSION_RADIUS = 10.0
PROTRUSION_HEIGHT = 8.0
SENSOR_HOLE_DIAMETER = 4.0
MOUNT_HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 0.8

body = s3d.cylinder("body", GEAR_RADIUS * 2, GEAR_WIDTH)
step = s3d.at(s3d.cylinder("step", STEP_RADIUS * 2, STEP_HEIGHT), z=GEAR_WIDTH)
s3d.join(body, step)
protrusion = s3d.at(s3d.cylinder("protrusion", PROTRUSION_RADIUS * 2, PROTRUSION_HEIGHT), z=GEAR_WIDTH + STEP_HEIGHT)
s3d.join(body, protrusion)
tooth_profile = s3d.rect(TOOTH_WIDTH, TOOTH_DEPTH, chamfer=CHAMFER_SIZE)
teeth = s3d.at(s3d.extrude("tooth", tooth_profile, TOOTH_HEIGHT), on=s3d.ring(TEETH_COUNT, STEP_RADIUS - TOOTH_DEPTH / 2), z=GEAR_WIDTH + STEP_HEIGHT)
s3d.join(body, teeth)
s3d.hole(body, SENSOR_HOLE_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, STEP_RADIUS))