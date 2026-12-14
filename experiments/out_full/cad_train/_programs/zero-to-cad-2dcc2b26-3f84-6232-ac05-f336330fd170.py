import sand3d as s3d

BODY_DIAMETER = 80.0
BODY_THICKNESS = 20.0
HUB_DIAMETER = 30.0
HUB_BORE_DIA = 10.0
TOOTH_WIDTH = 8.0
TOOTH_HEIGHT = 6.0
NUM_TEETH = 18
SLOT_COUNT = 4
SLOT_WIDTH = 5.0
SLOT_DEPTH = 12.0
SLOT_RADIUS = 45.0
CHAMFER_SIZE = 0.8

base_radius = BODY_DIAMETER / 2 - TOOTH_HEIGHT
tooth_center_radius = BODY_DIAMETER / 2 - TOOTH_HEIGHT / 2

g = s3d.cylinder("Gear", base_radius * 2, BODY_THICKNESS)
tooth = s3d.box("Tooth", TOOTH_WIDTH, TOOTH_HEIGHT, BODY_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, tooth_center_radius), rz=0)
s3d.join(g, teeth)
s3d.hole(g, HUB_BORE_DIA)
