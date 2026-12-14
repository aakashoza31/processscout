import sand3d as s3d
RADIUS = 10.15
STRAIGHT_HALF_LENGTH = 7.65
EXTRUDE_DEPTH = 50
capsule = s3d.extrude("Capsule", s3d.slot(2 * STRAIGHT_HALF_LENGTH + 2 * RADIUS, 2 * RADIUS), EXTRUDE_DEPTH, on=s3d.Frame().turn(rz=90))
