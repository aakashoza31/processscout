import sand3d as s3d

RACK_LENGTH = 80.0
RACK_WIDTH = 40.0
BASE_THICKNESS = 8.0
STEP_HEIGHT = 12.0
STEP_WIDTH = 20.0
TOOTH_PITCH = 6.0
TOOTH_HEIGHT = 10.0
TOOTH_BASE = 4.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0

step_inner_y = RACK_WIDTH / 2 - STEP_WIDTH
top_height = BASE_THICKNESS + STEP_HEIGHT
profile = s3d.poly([(-RACK_WIDTH / 2, 0), (RACK_WIDTH / 2, 0), (RACK_WIDTH / 2, top_height), (step_inner_y, top_height), (step_inner_y, BASE_THICKNESS), (-RACK_WIDTH / 2, BASE_THICKNESS)])
rack = s3d.extrude("Rack", profile, RACK_LENGTH, on=s3d.Frame((-RACK_LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.chamfer(rack, CHAMFER_SIZE, edges="top", angle=30)
hole_frames = [s3d.Frame((x, y, top_height)) for x in (-HOLE_SPACING_X / 2, HOLE_SPACING_X / 2) for y in (-HOLE_SPACING_Y / 2, HOLE_SPACING_Y / 2)]
s3d.hole(rack, HOLE_DIAMETER, on=hole_frames)