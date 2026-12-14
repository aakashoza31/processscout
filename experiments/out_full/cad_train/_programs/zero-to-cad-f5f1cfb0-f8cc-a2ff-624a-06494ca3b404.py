import sand3d as s3d

CAM_THICKNESS = 10.0
BASE_RADIUS = 30.0
SHAFT_DIAMETER = 8.0
LOBE_HEIGHT = 8.0
LOBE_WIDTH = 12.0
LOBE_ANGLE = 45.0
CHAMFER_DISTANCE = 0.5
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_RADIAL_OFFSET = 25.0
LOBE_PENETRATION = 1.0

cam = s3d.cylinder("Cam", BASE_RADIUS * 2, CAM_THICKNESS)
s3d.hole(cam, SHAFT_DIAMETER)
slot = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, CAM_THICKNESS), x=SLOT_RADIAL_OFFSET)
s3d.cut(cam, slot)
lobe_center_x = BASE_RADIUS - LOBE_HEIGHT / 2 + LOBE_PENETRATION
lobe = s3d.at(s3d.box("Lobe", LOBE_HEIGHT, LOBE_WIDTH, CAM_THICKNESS), x=lobe_center_x, rz=LOBE_ANGLE)
s3d.chamfer(lobe, CHAMFER_DISTANCE, edges="top bottom")
s3d.join(cam, lobe)