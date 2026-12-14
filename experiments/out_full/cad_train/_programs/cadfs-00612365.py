import sand3d as s3d

END_SPACING = 12.0
END_RADIUS = 4.0
EXTRUDE_OFFSET = 25.0
EXTRUDE_DEPTH = 7.0

capsule = s3d.extrude("Capsule", s3d.slot(END_SPACING + 2 * END_RADIUS, 2 * END_RADIUS), EXTRUDE_DEPTH)