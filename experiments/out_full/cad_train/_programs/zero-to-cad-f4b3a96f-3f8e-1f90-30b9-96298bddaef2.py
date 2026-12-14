import sand3d as s3d

MODULE_WIDTH = 80.0
MODULE_HEIGHT = 40.0
RACK_THICKNESS = 10.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
TOOTH_WIDTH = 8.0
TOOTH_DEPTH = 5.0
TOOTH_SPACING = 12.0
NUM_TEETH = 6
CHAMFER_SIZE = 0.5

rack = s3d.box("Rack", MODULE_WIDTH, MODULE_HEIGHT, RACK_THICKNESS)
pocket_tool = s3d.extrude("Pocket cutter", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), RACK_THICKNESS * 2, both=True)
s3d.cut(rack, s3d.at(pocket_tool, z=RACK_THICKNESS / 2))
tooth_tool = s3d.box("Tooth cutter", TOOTH_DEPTH + CHAMFER_SIZE * 2, TOOTH_WIDTH, TOOTH_DEPTH)
tooth_frames = s3d.grid(1, NUM_TEETH, 0, TOOTH_SPACING).move(x=MODULE_WIDTH / 2 - TOOTH_DEPTH / 2, z=TOOTH_DEPTH / 2)
s3d.cut(rack, s3d.at(tooth_tool, on=tooth_frames))
s3d.chamfer(rack, CHAMFER_SIZE, edges="side")