import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 4.0
HOLE_DIA = 6.0
HOLE_OFFSET = 20.0
HEM_THICKNESS = 2.0
HEM_HEIGHT = 4.0
CHAMFER_DISTANCE = 0.8
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0

base = s3d.extrude("base", s3d.rect(ARM_LENGTH, ARM_WIDTH, chamfer=CHAMFER_DISTANCE), ARM_THICKNESS)
s3d.hole(base, HOLE_DIA, on=(-ARM_LENGTH / 2 + HOLE_OFFSET, 0))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, ARM_WIDTH - 2 * HEM_THICKNESS, RIB_HEIGHT + ARM_THICKNESS / 1000), z=ARM_THICKNESS - ARM_THICKNESS / 1000, on=s3d.grid(3, 1, RIB_SPACING).move(x=-ARM_LENGTH / 2 + HOLE_OFFSET))
s3d.join(base, ribs)
hem_plus_x = s3d.at(s3d.box("hem plus x", HEM_THICKNESS, ARM_WIDTH, HEM_HEIGHT), x=ARM_LENGTH / 2 - HEM_THICKNESS / 2)
hem_minus_x = s3d.at(s3d.box("hem minus x", HEM_THICKNESS, ARM_WIDTH, HEM_HEIGHT), x=-ARM_LENGTH / 2 + HEM_THICKNESS / 2)
hem_plus_y = s3d.at(s3d.box("hem plus y", ARM_LENGTH, HEM_THICKNESS, HEM_HEIGHT), y=ARM_WIDTH / 2 - HEM_THICKNESS / 2)
hem_minus_y = s3d.at(s3d.box("hem minus y", ARM_LENGTH, HEM_THICKNESS, HEM_HEIGHT), y=-ARM_WIDTH / 2 + HEM_THICKNESS / 2)
s3d.join(base, hem_plus_x, hem_minus_x, hem_plus_y, hem_minus_y)