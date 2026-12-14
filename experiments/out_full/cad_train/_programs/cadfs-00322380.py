import sand3d as s3d

BRIM_MAJOR_RADIUS = 101.6
BRIM_MINOR_RADIUS = 63.5
BRIM_THICKNESS = 6.35
CROWN_MAJOR_RADIUS = 57.15
CROWN_MINOR_RADIUS = 47.625
CROWN_HEIGHT = 76.2
EDGE_RADIUS = 2.54
SEGMENT_COUNT = 128
AXIS_ANGLE = -45

brim = s3d.extrude("brim", s3d.ellipse(2 * BRIM_MAJOR_RADIUS, 2 * BRIM_MINOR_RADIUS), BRIM_THICKNESS)
crown = s3d.at(s3d.extrude("crown", s3d.ellipse(2 * CROWN_MAJOR_RADIUS, 2 * CROWN_MINOR_RADIUS), CROWN_HEIGHT), z=BRIM_THICKNESS)
hat = s3d.join(brim, crown)
hat = s3d.transform(hat, rz=AXIS_ANGLE)
s3d.fillet(hat, EDGE_RADIUS, edges="all")