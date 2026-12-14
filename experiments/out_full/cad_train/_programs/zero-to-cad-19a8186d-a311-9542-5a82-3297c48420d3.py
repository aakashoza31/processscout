import sand3d as s3d

SPAN = 60
ARM_WIDTH = 10
PLATE_THICKNESS = 10
PIN_DIAMETER = 6
COLLAR_DIAMETER = 12
COLLAR_HEIGHT = 5
PIN_LENGTH = 60

arm = s3d.box("arm", SPAN, ARM_WIDTH, PLATE_THICKNESS)
other_arm = s3d.at(s3d.box("cross_arm", SPAN, ARM_WIDTH, PLATE_THICKNESS), rz=90)
plate = s3d.join(arm, other_arm)
s3d.transform(plate, z=25)
collar = s3d.at(s3d.cylinder("collar", COLLAR_DIAMETER, COLLAR_HEIGHT), z=35)
pin = s3d.at(s3d.cylinder("pin", PIN_DIAMETER, PIN_LENGTH), z=0)
s3d.join(plate, collar, pin)
