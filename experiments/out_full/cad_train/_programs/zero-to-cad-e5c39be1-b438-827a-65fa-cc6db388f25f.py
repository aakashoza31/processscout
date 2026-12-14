import sand3d as s3d

HUB_DIAMETER = 30.0
HUB_HEIGHT = 12.0
SHOULDER_LENGTH = 20.0
ARM_WIDTH = 12.0
THICKNESS = HUB_HEIGHT
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 8.0
NUM_HOLES_PER_ARM = 2
OVERLAP = 1.0

hub = s3d.cylinder("hub", HUB_DIAMETER, THICKNESS)
arm = s3d.at(s3d.box("arm", SHOULDER_LENGTH, ARM_WIDTH, THICKNESS), x=HUB_DIAMETER / 2 - OVERLAP / 2 + SHOULDER_LENGTH / 2)
arms = [arm, s3d.transform(s3d.copy(arm), rz=90), s3d.transform(s3d.copy(arm), rz=180), s3d.transform(s3d.copy(arm), rz=270)]
s3d.join(hub, arms)
s3d.fillet(hub, FILLET_RADIUS, edges=["arm.side", "side"])