import sand3d as s3d

HALF_WIDTH = 25
BAR_LENGTH = 2300
END_BEVEL_LENGTH = 50

profile = s3d.poly([(-BAR_LENGTH / 2, HALF_WIDTH), (BAR_LENGTH / 2, HALF_WIDTH), (BAR_LENGTH / 2 - END_BEVEL_LENGTH, -HALF_WIDTH), (-BAR_LENGTH / 2 + END_BEVEL_LENGTH, -HALF_WIDTH)])
bar = s3d.extrude("mesh", profile, 2 * HALF_WIDTH, both=True)
