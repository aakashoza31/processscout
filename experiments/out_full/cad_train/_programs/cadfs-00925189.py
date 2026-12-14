import sand3d as s3d

INNER_HOLE_RADIUS = 4
COUNTERBORE_RADIUS = 5.25
COUNTERBORE_DEPTH = 4
RING_INNER_RADIUS = 10
RING_OUTER_RADIUS = 15
BODY_HEIGHT = 10
BASE_Z = 25
TAB_COUNT = 6
TAB_ROOT_RADIUS = 12
TAB_STEP_RADIUS = 18
TAB_TIP_RADIUS = 20.5
TAB_INNER_WIDTH = 2.5
TAB_OUTER_WIDTH = 6

body = s3d.extrude("annular body", s3d.circle(2 * RING_OUTER_RADIUS), BODY_HEIGHT)
s3d.hole(body, 2 * RING_INNER_RADIUS)
hub = s3d.extrude("central hub", s3d.circle(2 * COUNTERBORE_RADIUS), BODY_HEIGHT)
s3d.join(body, hub)
s3d.hole(body, 2 * INNER_HOLE_RADIUS)
lug_profile = s3d.poly([
    (TAB_ROOT_RADIUS, -TAB_INNER_WIDTH / 2),
    (TAB_STEP_RADIUS, -TAB_INNER_WIDTH / 2),
    (TAB_STEP_RADIUS, -TAB_OUTER_WIDTH / 2),
    (TAB_TIP_RADIUS, -TAB_OUTER_WIDTH / 2),
    (TAB_TIP_RADIUS, TAB_OUTER_WIDTH / 2),
    (TAB_STEP_RADIUS, TAB_OUTER_WIDTH / 2),
    (TAB_STEP_RADIUS, TAB_INNER_WIDTH / 2),
    (TAB_ROOT_RADIUS, TAB_INNER_WIDTH / 2),
])
lugs = s3d.extrude("radial lug", lug_profile, BODY_HEIGHT)
s3d.join(body, s3d.at(lugs, on=s3d.ring(TAB_COUNT, 0)))