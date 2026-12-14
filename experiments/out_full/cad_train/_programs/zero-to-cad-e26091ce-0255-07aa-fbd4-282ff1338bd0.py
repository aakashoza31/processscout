import sand3d as s3d

KNOB_LENGTH = 70
BASE_HEIGHT = 15
SHOULDER_HEIGHT = 25
BASE_THICKNESS = 5
STEP_WIDTH = 30
WALL_THICKNESS = 0.6
DOWEL_DIAMETER = 5
FILLET_RADIUS = 0.8
CHAMFER_DISTANCE = 0.3
SLOT_DEPTH = 0.5

base = s3d.at(s3d.box("base", KNOB_LENGTH, BASE_THICKNESS, BASE_HEIGHT), y=2.5, z=5)
shoulder = s3d.at(s3d.box("shoulder", STEP_WIDTH, BASE_THICKNESS, SHOULDER_HEIGHT), y=-2.5)
part = s3d.join(base, shoulder)
s3d.fillet(part, FILLET_RADIUS, edges="side")
front = s3d.Frame((0, 5, 12.5), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(part, DOWEL_DIAMETER, on=front)
slot = s3d.at(s3d.box("slot", STEP_WIDTH * 0.8, SLOT_DEPTH, 2), y=4.75, z=7.75)
s3d.cut(part, slot)