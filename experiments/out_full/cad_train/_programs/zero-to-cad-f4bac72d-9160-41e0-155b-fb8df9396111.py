import sand3d as s3d
import math

GEAR_OUTER_RADIUS = 40
GEAR_THICKNESS = 15
NUM_TEETH = 24
TOOTH_DEPTH = 5
TOOTH_PITCH = 2 * math.pi * GEAR_OUTER_RADIUS / NUM_TEETH
TOOTH_WIDTH = TOOTH_PITCH * 0.6
SHAFT_RADIUS = 8
SHAFT_EXTEND = 20
DOWEL_HOLE_RADIUS = 3
KEY_WIDTH = 6
KEY_DEPTH = 4
MOUNT_HOLE_RADIUS = 2.5
MOUNT_RADIUS = GEAR_OUTER_RADIUS - 8
CHAMFER_SIZE = 1

gear = s3d.cylinder("gear", 2 * GEAR_OUTER_RADIUS, GEAR_THICKNESS)
shaft = s3d.cylinder("shaft", 2 * SHAFT_RADIUS, GEAR_THICKNESS + SHAFT_EXTEND)
s3d.join(gear, shaft)
tooth_tool = s3d.extrude("tooth cutter", s3d.rect(TOOTH_WIDTH, TOOTH_DEPTH), GEAR_THICKNESS + 2 * CHAMFER_SIZE)
tooth_tool = s3d.at(tooth_tool, z=-CHAMFER_SIZE)
s3d.cut(gear, s3d.at(tooth_tool, on=s3d.ring(NUM_TEETH, GEAR_OUTER_RADIUS)))
key_tool = s3d.box("keyway cutter", KEY_DEPTH + 2 * CHAMFER_SIZE, GEAR_THICKNESS, KEY_WIDTH)
key_tool = s3d.at(key_tool, x=GEAR_OUTER_RADIUS - KEY_DEPTH / 2, y=0, z=GEAR_THICKNESS / 2 - KEY_WIDTH / 2)
s3d.cut(gear, key_tool)
s3d.hole(gear, 2 * DOWEL_HOLE_RADIUS)
s3d.hole(gear, 2 * MOUNT_HOLE_RADIUS, on=s3d.ring(4, MOUNT_RADIUS))
s3d.chamfer(gear, CHAMFER_SIZE, edges="cut", angle=30)