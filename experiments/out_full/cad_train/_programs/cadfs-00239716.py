import sand3d as s3d

OUTER_HALF = 90.0
OUTER_CORNER_RADIUS = 10.0
BASE_THICKNESS = 6.0
HOLE_OFFSET = 65.0
HOLE_RADIUS = 6.0
POST_HALF = 30.0
POST_CORNER_RADIUS = 5.0
POST_INNER_HALF = 27.0
POST_INNER_CORNER_RADIUS = 2.0
POST_HEIGHT = 2714.7

base = s3d.extrude("ParametricPart", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF, r=OUTER_CORNER_RADIUS), BASE_THICKNESS)
s3d.hole(base, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
outer = s3d.extrude("post outer", s3d.rect(2 * POST_HALF, 2 * POST_HALF, r=POST_CORNER_RADIUS), POST_HEIGHT, on=base.face("top"))
inner = s3d.extrude("post inner", s3d.rect(2 * POST_INNER_HALF, 2 * POST_INNER_HALF, r=POST_INNER_CORNER_RADIUS), POST_HEIGHT + 2.0, on=base.face("top").offset(-1.0))
s3d.cut(outer, inner)
s3d.join(base, outer)