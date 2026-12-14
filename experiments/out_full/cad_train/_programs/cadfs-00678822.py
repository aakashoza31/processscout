import sand3d as s3d

TOOTH_COUNT = 24
GEAR_RADIUS = 53.721
TOOTH_ROOT_RADIUS = 58.674
TOOTH_TIP_RADIUS = 63.5
GEAR_THICKNESS = 25.0
STAR_OUTER_RADIUS = 26.77
STAR_INNER_RADIUS = 10.88
STAR_HEIGHT = 10.0
BEVEL_WIDTH = 1.5
GEAR_MODULE = 2 * TOOTH_TIP_RADIUS / (TOOTH_COUNT + 2)

# The source's ten-point outline for the raised central star, in millimetres.
STAR_OUTLINE = [(0.0, 23.83), (8.38, 7.72), (26.77, 7.72), (12.19, -4.72), (16.83, -18.55), (0.0, -10.88), (-16.83, -18.55), (-12.19, -4.72), (-26.77, 7.72), (-8.38, 7.72)]

gear = s3d.gear("Gear", TOOTH_COUNT, GEAR_MODULE, GEAR_THICKNESS)
star = s3d.extrude("CentralStar", s3d.poly(STAR_OUTLINE), STAR_HEIGHT)
star = s3d.at(star, z=GEAR_THICKNESS - 0.001)
s3d.join(gear, star)
s3d.chamfer(gear, BEVEL_WIDTH, angle=35)
