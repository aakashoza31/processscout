import sand3d as s3d

HALF_STRAIGHT_LENGTH = 64
END_RADIUS = 36
HEIGHT = 165

body = s3d.extrude("Capsule", s3d.slot(2 * (HALF_STRAIGHT_LENGTH + END_RADIUS), 2 * END_RADIUS), HEIGHT)
