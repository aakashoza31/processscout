import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 20
BASE_HEIGHT = 8
ARM_WIDTH = 12
ARM_DEPTH = 4
ARM_HEIGHT = 3

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
arm = s3d.at(s3d.box("Arm", ARM_WIDTH, ARM_DEPTH, ARM_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, arm)
