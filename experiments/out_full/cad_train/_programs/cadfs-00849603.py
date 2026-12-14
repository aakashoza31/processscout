import sand3d as s3d

OUTER_HALF_X = 165
OUTER_HALF_Y = 209
INNER_HALF_X = 130
INNER_HALF_Y = 186
EXTRUSION_OFFSET = 25
OUTER_DEPTH = 173
CAVITY_DEPTH = 155

solid = s3d.box("ParametricSolid", 2 * OUTER_HALF_X, 2 * OUTER_HALF_Y, OUTER_DEPTH)
s3d.pocket(solid, s3d.rect(2 * INNER_HALF_X, 2 * INNER_HALF_Y), depth=CAVITY_DEPTH, on=solid.face("top"))