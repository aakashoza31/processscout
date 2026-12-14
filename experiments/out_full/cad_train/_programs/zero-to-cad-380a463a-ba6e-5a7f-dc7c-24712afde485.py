import sand3d as s3d

L_LONG = 80
L_SHORT = 50
LEG_W = 20
THICK = 10
RELIEF_W = 12
RELIEF_H = 6
HOLE_D = 6
HOLE_OFFSET = 15
MOUNT_HOLE_D = 4
MOUNT_SPACING = 20
MOUNT_COUNT = 3
RIB_W = 6
RIB_H = 4
RIB_OFFSET = 10
FILLET_RADIUS = 1

part = s3d.extrude("L_bracket", s3d.poly([(0, 0), (L_LONG, 0), (L_LONG, LEG_W), (LEG_W, LEG_W), (LEG_W, L_SHORT), (0, L_SHORT)]), THICK)
s3d.pocket(part, s3d.rect(RELIEF_W, RELIEF_H), depth=THICK, on=s3d.Frame((LEG_W / 2, LEG_W / 2, THICK)))
s3d.hole(part, HOLE_D, on=s3d.Frame((LEG_W / 2, HOLE_OFFSET, THICK)))
s3d.hole(part, MOUNT_HOLE_D, on=[s3d.Frame((L_LONG - i * MOUNT_SPACING, LEG_W / 2, THICK)) for i in range(MOUNT_COUNT)])
s3d.fillet(part, FILLET_RADIUS, edges="side")