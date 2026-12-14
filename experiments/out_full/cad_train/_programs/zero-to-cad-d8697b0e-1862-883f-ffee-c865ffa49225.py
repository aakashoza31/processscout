import sand3d as s3d
import math

GEAR_RADIUS = 30.0
GEAR_WIDTH = 20.0
NUM_TEETH = 12
TOOTH_DEPTH = 4.0
LEAD_ANGLE_DEG = 19.0
SHOULDER_LENGTH = 8.0
KEYWAY_WIDTH = 3.0
CHAMFER_SIZE = 0.5

pitch = 2 * math.pi * GEAR_RADIUS / NUM_TEETH
tooth_width = pitch / 2.0
lead = math.tan(LEAD_ANGLE_DEG * math.pi / 180.0) * math.pi * (2 * GEAR_RADIUS)
twist_angle = (GEAR_WIDTH / lead) * 360.0
hub_radius = GEAR_RADIUS * 0.4
keyway_depth = hub_radius * 0.6
cutter_clearance = CHAMFER_SIZE
cutter_depth = GEAR_WIDTH + 2.0 * cutter_clearance
cutter_start_z = -cutter_clearance

gear = s3d.cylinder("Gear", 2 * GEAR_RADIUS, GEAR_WIDTH)
tooth_tool = s3d.extrude("Helical groove tool", s3d.rect(tooth_width, TOOTH_DEPTH), cutter_depth, twist=twist_angle)
tooth_tool = s3d.at(tooth_tool, x=GEAR_RADIUS - TOOTH_DEPTH / 2.0, z=cutter_start_z)
s3d.cut(gear, tooth_tool)
shoulder_tool = s3d.cylinder("Shoulder recess tool", 2 * hub_radius, SHOULDER_LENGTH)
s3d.cut(gear, shoulder_tool)
keyway_tool = s3d.box("Keyway tool", KEYWAY_WIDTH, keyway_depth, cutter_depth)
keyway_tool = s3d.at(keyway_tool, z=cutter_start_z)
s3d.cut(gear, keyway_tool)
s3d.chamfer(gear, CHAMFER_SIZE, angle=80.0)
