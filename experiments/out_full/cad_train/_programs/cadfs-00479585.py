import sand3d as s3d

STRAIGHT_HALF_LENGTH = 47.625
END_RADIUS = 0.992
EXTRUSION_DEPTH = 1.5875

part = s3d.extrude("ExtrudedCapsule", s3d.slot(2 * STRAIGHT_HALF_LENGTH + 2 * END_RADIUS, 2 * END_RADIUS), EXTRUSION_DEPTH, both=True)
