import sand3d as s3d

HUB_RADIUS = 15.0
HUB_HEIGHT = 10.0
ARM_LENGTH = 40.0
ARM_WIDTH = 10.0
ARM_THICKNESS = 8.0

body = s3d.cylinder("cross_body", HUB_RADIUS * 2, HUB_HEIGHT)
arms = s3d.at(s3d.box("arm", ARM_WIDTH, ARM_THICKNESS, ARM_LENGTH), on=s3d.ring(3, 0))
s3d.join(body, arms)
