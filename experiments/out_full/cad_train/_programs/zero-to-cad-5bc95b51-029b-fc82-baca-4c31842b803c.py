import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
OUTER_DEPTH = 30.0
WALL_THICKNESS = 4.0
FRONT_CHAMFER = 2.0
BACK_RELIEF_WIDTH = 40.0
BACK_RELIEF_HEIGHT = 30.0
BACK_RELIEF_DEPTH = 6.0
STAR_OUTER_RADIUS = 12.0
STAR_INNER_RADIUS = 5.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING_X = 30.0
MOUNT_HOLE_SPACING_Y = 20.0

shell = s3d.box("Shell", OUTER_WIDTH, OUTER_HEIGHT, OUTER_DEPTH)
s3d.chamfer(shell, FRONT_CHAMFER, edges="top")
# The ten listed coordinates alternate the two radii at 36-degree intervals to make a centred five-point star.
STAR_POINTS = [
    (12.00, 0.00), (4.05, 2.94), (3.71, 11.41), (-1.55, 4.76),
    (-9.71, 7.05), (-12.00, 0.00), (-4.05, -2.94), (-3.71, -11.41),
    (1.55, -4.76), (9.71, -7.05),
]
star_tool = s3d.extrude("Star opening", s3d.poly(STAR_POINTS), OUTER_DEPTH)
s3d.cut(shell, star_tool)
s3d.pocket(shell, s3d.rect(BACK_RELIEF_WIDTH, BACK_RELIEF_HEIGHT), depth=BACK_RELIEF_DEPTH)
s3d.hole(shell, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))