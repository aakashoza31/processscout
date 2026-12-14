import sand3d as s3d

STRAIGHT_HALF_LENGTH = 19.2
END_RADIUS = 11
EXTRUSION_DEPTH = 145

capsule = s3d.extrude("Extruded capsule", s3d.slot(2 * STRAIGHT_HALF_LENGTH + 2 * END_RADIUS, 2 * END_RADIUS), EXTRUSION_DEPTH)