import sand3d as s3d

EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 38.1
FILLET_RADIUS = 24.53
SHELL_THICKNESS = 2.54
# The original six measured vertices of the hexagonal sketch, rounded to 0.01 mm.
PROFILE_POINTS = [(17.31, -30.53), (-17.79, -30.26), (-35.10, 0.27), (-17.31, 30.53), (17.79, 30.26), (35.10, -0.27)]

body = s3d.extrude("Hollow_Fillet_Shell", s3d.poly(PROFILE_POINTS), EXTRUSION_DEPTH)
s3d.shell(body, SHELL_THICKNESS, open="top")