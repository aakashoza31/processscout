import sand3d as s3d

OVERALL_HEIGHT = 152.4
REAR_STEP = 25.4
OVERALL_LENGTH = 76.2
EXTRUSION_DEPTH = 152.4
HOLE_RADIUS = 12.7
HOLE_DEPTH = 33.528
HOLE_HEIGHT = 76.2
HOLE_OFFSET = 38.1

body = s3d.extrude("Stepped_Plate", s3d.poly([(-38.1, -76.2), (38.1, -76.2), (38.1, 76.2), (12.7, 76.2), (12.7, -50.8), (-38.1, -50.8)]), EXTRUSION_DEPTH)
s3d.hole(body, 25.4, on=s3d.Frame((38.1, 0, 114.3), normal=(-1, 0, 0)), depth=HOLE_DEPTH)