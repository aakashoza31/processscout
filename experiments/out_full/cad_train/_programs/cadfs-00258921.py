import sand3d as s3d
OUTER_RADIUS = 23.0505
INNER_RADIUS = 16.7005
BASE_DEPTH = 50.8
FIRST_ADDITION = 25.4
TOP_ADDITION = 7.62
CAVITY_DEPTH = 7.62
TOTAL_HEIGHT = BASE_DEPTH + FIRST_ADDITION + TOP_ADDITION
CAVITY_FLOOR_HEIGHT = TOTAL_HEIGHT - CAVITY_DEPTH
outer_diameter = 2 * OUTER_RADIUS
inner_diameter = 2 * INNER_RADIUS
body = s3d.cylinder("ParametricSolid", outer_diameter, TOTAL_HEIGHT)
s3d.hole(body, inner_diameter, depth=CAVITY_DEPTH, on=body.face("top"))