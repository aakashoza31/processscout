import sand3d as s3d
PROFILE_LENGTH = 215.0
PROFILE_WIDTH = 75.0
EXTRUSION_DEPTH = 65.0
EDGE_RADIUS = 15.0
capsule = s3d.extrude("Capsule", s3d.slot(PROFILE_LENGTH, PROFILE_WIDTH), EXTRUSION_DEPTH)
s3d.fillet(capsule, EDGE_RADIUS, edges="top bottom")