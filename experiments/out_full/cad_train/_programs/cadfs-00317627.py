import sand3d as s3d

OUTER_WIDTH = 9.5
OUTER_HEIGHT = 17.72
WALL_THICKNESS = 1.0
DEPTH = 25.4

INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS

outer = s3d.rect(OUTER_WIDTH, OUTER_HEIGHT)
inner = s3d.rect(INNER_WIDTH, INNER_HEIGHT)
tube = s3d.extrude("RectangularTube", outer, DEPTH)
s3d.cut(tube, s3d.extrude("opening", inner, DEPTH))
s3d.at(tube, x=OUTER_WIDTH / 2, y=OUTER_HEIGHT / 2)