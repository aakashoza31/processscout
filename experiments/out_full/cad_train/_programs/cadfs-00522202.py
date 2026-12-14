import sand3d as s3d

BLOCK_WIDTH = 30
BLOCK_HEIGHT = 30
OUTER_RADIUS = 15
INNER_RADIUS = 12.5
EXTRUSION_DEPTH = 25
CIRCLE_SEGMENTS = 128

rectangle = s3d.at(
    s3d.extrude("rectangle", s3d.rect(BLOCK_WIDTH, BLOCK_HEIGHT), EXTRUSION_DEPTH),
    x=BLOCK_WIDTH / 4,
)
lobe = s3d.at(
    s3d.cylinder("outer lobe", 2 * OUTER_RADIUS, EXTRUSION_DEPTH),
    x=-BLOCK_WIDTH / 4,
)
profile = s3d.join(rectangle, lobe)
s3d.hole(profile, 2 * INNER_RADIUS, on=(-BLOCK_WIDTH / 4, 0))