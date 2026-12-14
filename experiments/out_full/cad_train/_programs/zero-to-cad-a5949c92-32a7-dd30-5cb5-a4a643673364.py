import sand3d as s3d

OUTER_WIDTH = 80
OUTER_DEPTH = 70
HEIGHT = 30
INNER_WIDTH = 70
INNER_DEPTH = 60
BOTTOM_FILLET = 2
ANCHOR_DIAMETER = 5
ANCHOR_OFFSET_Z = 10

CAVITY_HEIGHT = HEIGHT - BOTTOM_FILLET

body = s3d.box("XMountSocket", OUTER_WIDTH, OUTER_DEPTH, HEIGHT)
s3d.fillet(body, BOTTOM_FILLET, edges="bottom")
cavity_profile = s3d.poly([
    (-INNER_WIDTH / 2, -INNER_DEPTH / 2),
    (INNER_WIDTH / 2, -INNER_DEPTH / 2),
    (INNER_WIDTH / 2, INNER_DEPTH * 0.1),
    (0, INNER_DEPTH / 2),
    (-INNER_WIDTH / 2, INNER_DEPTH * 0.1),
])
cavity = s3d.extrude("CavityCutter", cavity_profile, CAVITY_HEIGHT)
s3d.cut(body, cavity)
anchor_tool = s3d.cylinder("AnchorHoleCutter", ANCHOR_DIAMETER, OUTER_DEPTH + INNER_DEPTH)
anchor_tool = s3d.at(anchor_tool, x=0, y=0, z=ANCHOR_OFFSET_Z, rx=90)
s3d.cut(body, anchor_tool)