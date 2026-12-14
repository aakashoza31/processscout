import sand3d as s3d

HUB_OUTER_DIA = 80.0
HUB_INNER_DIA = 40.0
HUB_WIDTH = 20.0
WALL_THICKNESS = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
SPLINE_AMPLITUDE = 3.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 3.0

hub = s3d.at(s3d.tube("hub", HUB_OUTER_DIA, HUB_INNER_DIA, HUB_WIDTH), y=HUB_WIDTH / 2, rx=90)
s3d.fillet(hub, FILLET_RADIUS, edges="top bottom")

cavity = s3d.at(s3d.tube("sealed cavity", HUB_OUTER_DIA - 2 * WALL_THICKNESS, HUB_INNER_DIA + 2 * WALL_THICKNESS, HUB_WIDTH - 2 * WALL_THICKNESS), y=HUB_WIDTH / 4, rx=90)
s3d.cut(hub, cavity)

keyway = s3d.at(s3d.box("keyway tool", KEYWAY_WIDTH, HUB_WIDTH, KEYWAY_DEPTH), x=HUB_OUTER_DIA / 2 - WALL_THICKNESS / 2, z=-KEYWAY_DEPTH)
s3d.cut(hub, keyway)

profile = s3d.poly([
    (HUB_INNER_DIA / 2, -HUB_WIDTH / 4),
    (HUB_INNER_DIA / 2 + SPLINE_AMPLITUDE, -HUB_WIDTH / 8),
    (HUB_INNER_DIA / 2 + SPLINE_AMPLITUDE * 2, 0),
    (HUB_INNER_DIA / 2 + SPLINE_AMPLITUDE, HUB_WIDTH / 8),
    (HUB_INNER_DIA / 2, HUB_WIDTH / 4),
])
spline_tool = s3d.at(s3d.extrude("spline pocket tool", profile, WALL_THICKNESS + 2), z=-(WALL_THICKNESS + 2) / 2)
s3d.cut(hub, spline_tool)
