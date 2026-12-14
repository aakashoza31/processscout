import sand3d as s3d

LEFT_X = -26.41
RIGHT_TANGENT_X = 5.59
RIGHT_X = 8.59
TOP_Y = 8.89
BOTTOM_Y = -41.61
CORNER_RADIUS = 3.0
PLATE_THICKNESS = 2.5
EXTRUSION_OFFSET = 25.0

plate = s3d.extrude("Plate", s3d.poly([
    (LEFT_X, TOP_Y),
    (RIGHT_TANGENT_X, TOP_Y),
    s3d.arc(center=(RIGHT_TANGENT_X, TOP_Y - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=0),
    (RIGHT_X, BOTTOM_Y + CORNER_RADIUS),
    s3d.arc(center=(RIGHT_TANGENT_X, BOTTOM_Y + CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=-90),
    (LEFT_X, BOTTOM_Y),
]), PLATE_THICKNESS)
plate = s3d.at(plate, z=EXTRUSION_OFFSET)