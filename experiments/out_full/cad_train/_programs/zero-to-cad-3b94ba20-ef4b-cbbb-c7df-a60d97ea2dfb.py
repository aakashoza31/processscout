import sand3d as s3d

GEAR_DIA = 80.0
GEAR_THICKNESS = 10.0
TOOTH_COUNT = 18
TOOTH_WIDTH = 5.0
TOOTH_HEIGHT = 8.0
HUB_DIA = 30.0
HUB_LENGTH = 12.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = HUB_LENGTH
CHAMFER_DIST = 0.5

body = s3d.cylinder("gear body", GEAR_DIA, GEAR_THICKNESS)
hub = s3d.cylinder("hub", HUB_DIA, HUB_LENGTH)
s3d.join(body, hub)
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, HUB_LENGTH + GEAR_THICKNESS), y=HUB_DIA / 2 + SLOT_WIDTH / 2)
slot_pair = [slot, s3d.transform(s3d.copy(slot), mirror="y")]
s3d.cut(body, slot_pair)
s3d.chamfer(body, CHAMFER_DIST, edges="cut", angle=30)