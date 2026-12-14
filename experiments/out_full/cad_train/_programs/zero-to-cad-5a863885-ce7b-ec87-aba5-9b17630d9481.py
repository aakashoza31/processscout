import sand3d as s3d

GEAR_OUTER_RADIUS = 30.0
GEAR_TOOTH_HEIGHT = 5.0
GEAR_TOOTH_WIDTH = 6.0
GEAR_THICKNESS = 5.0
NUM_TEETH = 12
KEYWAY_WIDTH = 4.0
KEYWAY_LENGTH = 20.0
KEYWAY_OFFSET = 0.0
CHAMFER_DISTANCE = 0.5
OVERLAP = 1.5

radius_center = GEAR_OUTER_RADIUS - GEAR_TOOTH_WIDTH / 2 + OVERLAP
gear = s3d.cylinder("gear", 2 * GEAR_OUTER_RADIUS, GEAR_THICKNESS)
teeth = s3d.at(s3d.box("tooth", GEAR_TOOTH_WIDTH, GEAR_TOOTH_HEIGHT, GEAR_THICKNESS), on=s3d.ring(NUM_TEETH, radius_center))
s3d.join(gear, teeth)
keyway = s3d.at(s3d.extrude("keyway", s3d.rect(KEYWAY_WIDTH, KEYWAY_LENGTH), 2 * GEAR_THICKNESS), x=KEYWAY_OFFSET, z=-GEAR_THICKNESS / 2)
s3d.cut(gear, keyway)
s3d.chamfer(gear, CHAMFER_DISTANCE, edges="side")