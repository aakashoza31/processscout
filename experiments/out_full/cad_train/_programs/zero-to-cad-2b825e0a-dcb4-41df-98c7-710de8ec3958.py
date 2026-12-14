import sand3d as s3d

HUB_DIAMETER = 80.0
HUB_THICKNESS = 15.0
NOTCH_WIDTH = 20.0
BOLT_HOLE_DIA = 5.0
BOLT_HOLE_RADIUS = HUB_DIAMETER / 2.0 - 10.0
BOLT_COUNT = 6
CHAMFER_SIZE = 0.8

hub = s3d.cylinder("SplitSprocketHub", HUB_DIAMETER, HUB_THICKNESS)
slot = s3d.at(s3d.box("SplitSlotCutter", NOTCH_WIDTH, HUB_THICKNESS * 2, HUB_THICKNESS / 2), x=HUB_DIAMETER / 2 - NOTCH_WIDTH / 2, z=HUB_THICKNESS / 2 - HUB_THICKNESS / 4)
s3d.cut(hub, slot)
s3d.hole(hub, BOLT_HOLE_DIA, on=s3d.ring(BOLT_COUNT, BOLT_HOLE_RADIUS))
s3d.chamfer(hub, CHAMFER_SIZE, edges="cut", angle=30)