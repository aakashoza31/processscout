import sand3d as s3d

BASE_DIAMETER = 80.0
TOP_DIAMETER = 40.0
GEAR_WIDTH = 20.0
NUM_TEETH = 24
TOOTH_WIDTH = 4.0
TOOTH_HEIGHT = 6.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 8.0
KEYWAY_SPLIT_ANGLE = 15.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 1.0

gear = s3d.cone("Gear", BASE_DIAMETER, GEAR_WIDTH, d2=TOP_DIAMETER)
mid_radius = (BASE_DIAMETER / 2 + TOP_DIAMETER / 2) / 2
cutter_depth = GEAR_WIDTH + GEAR_WIDTH / 10
cutter_a = s3d.at(s3d.box("keyway cutter A", KEYWAY_WIDTH, KEYWAY_DEPTH, cutter_depth), x=mid_radius, z=GEAR_WIDTH / 2, rz=-KEYWAY_SPLIT_ANGLE / 2)
cutter_b = s3d.at(s3d.box("keyway cutter B", KEYWAY_WIDTH, KEYWAY_DEPTH, cutter_depth), x=mid_radius, z=GEAR_WIDTH / 2, rz=KEYWAY_SPLIT_ANGLE / 2)
s3d.cut(gear, cutter_a, cutter_b)