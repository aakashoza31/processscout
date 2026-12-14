import sand3d as s3d
import math

GEAR_HEIGHT = 60.0
TOP_DIAMETER = 30.0
BOTTOM_DIAMETER = 80.0
CENTRAL_HOLE_DIAMETER = 15.0
NUM_TEETH = 30
TOOTH_DEPTH = 5.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_HEAD_DIAMETER = 9.0
BOLT_HEAD_DEPTH = 2.0
NUM_BOLTS = 8
BOLT_CIRCLE_OFFSET = 10.0
CHAMFER_SIZE = 0.5

gear = s3d.cone("Gear", GEAR_HEIGHT * 2, BOTTOM_DIAMETER / 2, d2=TOP_DIAMETER)
tooth_width = 2 * math.pi * (BOTTOM_DIAMETER / 2) / NUM_TEETH * 0.6
tooth_tool = s3d.box("tooth cutter", TOOTH_DEPTH, tooth_width, GEAR_HEIGHT + 1)
tooth_tools = s3d.at(tooth_tool, on=s3d.ring(NUM_TEETH, BOTTOM_DIAMETER / 2))
s3d.cut(gear, tooth_tools)
s3d.hole(gear, CENTRAL_HOLE_DIAMETER)
bolt_circle_radius = BOTTOM_DIAMETER / 2 - BOLT_CIRCLE_OFFSET
bolt_frames = s3d.ring(NUM_BOLTS, bolt_circle_radius)
s3d.hole(gear, BOLT_HOLE_DIAMETER, on=bolt_frames)
bottom_bolt_frames = s3d.ring(NUM_BOLTS, bolt_circle_radius, on=gear.face("bottom"))
s3d.hole(gear, BOLT_HOLE_DIAMETER, cbore=(BOLT_HEAD_DIAMETER, BOLT_HEAD_DEPTH), on=bottom_bolt_frames)
s3d.chamfer(gear, CHAMFER_SIZE, angle=30)