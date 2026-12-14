import sand3d as s3d
MAIN_WIDTH = 48.4
MAIN_HEIGHT = 76.18
MAIN_DEPTH = 25
ARM_WIDTH = 36.9687000000000
ARM_HEIGHT = 30.92
ARM_DEPTH = 16.95
main = s3d.at(s3d.box("main", MAIN_WIDTH, MAIN_HEIGHT, MAIN_DEPTH), x=-5. , y=0.)
arm = s3d.at(s3d.box("arm", ARM_WIDTH, ARM_HEIGHT, ARM_DEPTH), x=36.63, y=-22.11)
s3d.join(main, arm)