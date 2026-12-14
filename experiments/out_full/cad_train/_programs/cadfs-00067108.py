import sand3d as s3d

CIRCLE_RADIUS = 24.92
ARC_MID_X = 38.26
SHAFT_RADIUS = 11.07
LOWER_DEPTH = 762.0
SHAFT_DEPTH = 609.6
COLLAR_HALF_DEPTH = 63.5
EDGE_FILLET = 6.35
EDGE_CHAMFER = 5.08

ARC_CENTER_X = (ARC_MID_X * ARC_MID_X - CIRCLE_RADIUS * CIRCLE_RADIUS) / (2 * ARC_MID_X)
ARC_RADIUS = ARC_MID_X - ARC_CENTER_X
PROFILE = s3d.poly([
    s3d.arc(center=(0, 0), r=CIRCLE_RADIUS, start=90, end=270),
    s3d.arc(center=(ARC_CENTER_X, 0), r=ARC_RADIUS, start=-90, end=90),
])

main = s3d.at(s3d.cylinder("Main shaft", 2 * SHAFT_RADIUS, LOWER_DEPTH + SHAFT_DEPTH), z=0)
lower = s3d.at(s3d.extrude("Lower swept profile", PROFILE, LOWER_DEPTH), z=0)
collar = s3d.at(s3d.extrude("Collar", PROFILE, 2 * COLLAR_HALF_DEPTH), z=LOWER_DEPTH - COLLAR_HALF_DEPTH)
s3d.join(main, lower, collar)
s3d.soften(main, EDGE_FILLET, angle=25)
s3d.chamfer(main, EDGE_CHAMFER, angle=60)