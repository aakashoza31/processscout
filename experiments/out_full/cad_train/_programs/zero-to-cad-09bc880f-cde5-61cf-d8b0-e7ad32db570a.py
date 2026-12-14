import sand3d as s3d
TOTAL_LENGTH = 80.0
SECTION_COUNT = 5
RADIUS_START = 20.0
RADIUS_MID = 12.0
RADIUS_END = 20.0
SHAFT_RADIUS = 8.0
SPLINE_TOOTH_WIDTH = 2.0
SPLINE_TOOTH_DEPTH = 3.0
SPLINE_TOOTH_COUNT = 12
FILLET_RADIUS = 1.0

shape = s3d.loft("Yoke",
    s3d.at(s3d.circle(2 * RADIUS_START), z=0),
    s3d.at(s3d.circle(2 * RADIUS_MID), z=TOTAL_LENGTH * 0.25),
    s3d.at(s3d.circle(2 * RADIUS_MID), z=TOTAL_LENGTH * 0.75),
    s3d.at(s3d.circle(2 * RADIUS_START), z=TOTAL_LENGTH * 1.5),
    s3d.at(s3d.circle(2 * RADIUS_END), z=TOTAL_LENGTH * 2.5))
s3d.hole(shape, 2 * SHAFT_RADIUS)
s3d.soften(shape, FILLET_RADIUS)