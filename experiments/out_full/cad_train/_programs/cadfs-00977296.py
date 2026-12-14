import sand3d as s3d
import math

HALF_WIDTH = 2.5
END_CENTER_OFFSET = 2.5
EXTRUSION_DEPTH = 5.0
DRAFT_ANGLE = 3.0

capsule = s3d.extrude("Capsule", s3d.slot(2 * (END_CENTER_OFFSET + HALF_WIDTH), 2 * HALF_WIDTH), EXTRUSION_DEPTH, taper=DRAFT_ANGLE)
capsule = s3d.transform(capsule, rz=90)
capsule