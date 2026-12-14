import sand3d as s3d

PLATE_X = 80
PLATE_Y = 30
PLATE_T = 4
FUNNEL_BOTTOM_D = 30
FUNNEL_TOP_D = 59.46
FUNNEL_H = 56
WALL = 2
MOUNT_HOLE_D = 5

plate = s3d.box("mounting plate", PLATE_X, PLATE_Y, PLATE_T)
funnel_outer = s3d.cone("funnel outer", FUNNEL_BOTTOM_D, FUNNEL_H, d2=FUNNEL_TOP_D)
funnel_inner = s3d.cone("funnel inside", FUNNEL_BOTTOM_D - 2 * WALL, FUNNEL_H, d2=FUNNEL_TOP_D - 2 * WALL)
funnel_inner = s3d.at(funnel_inner, z=PLATE_T)
funnel = s3d.cut(funnel_outer, funnel_inner)
funnel = s3d.at(funnel, z=PLATE_T)
s3d.join(plate, funnel)
s3d.hole(plate, FUNNEL_BOTTOM_D - 2 * WALL, depth=PLATE_T)
s3d.hole(plate, MOUNT_HOLE_D, on=[(-30, 0), (30, 0)])