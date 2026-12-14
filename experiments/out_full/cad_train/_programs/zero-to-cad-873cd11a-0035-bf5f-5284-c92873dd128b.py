import sand3d as s3d

WIDTH = 50.0
DEPTH = 30.0
THICKNESS = 8.0
TOP_FILLET_RADIUS = 2.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 12.0
KEYWAY_CUT_DEPTH = 8.0
KEYWAY_CHAMFER = 0.5
MOUNTING_HOLE_DIA = 3.0
MOUNTING_HOLE_SPACING = 20.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 10.0
RIB_THICKNESS = 2.0

body = s3d.box("Spacer", WIDTH, DEPTH, THICKNESS)
s3d.fillet(body, TOP_FILLET_RADIUS, edges="top")
s3d.hole(body, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING))
ribs = s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(ribs, y=RIB_SPACING, z=THICKNESS)
upper_rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=RIB_SPACING, z=THICKNESS + RIB_HEIGHT)
s3d.join(body, ribs, upper_rib)
inner_x = WIDTH / 2 - KEYWAY_CUT_DEPTH
outer_x = WIDTH / 2 + TOP_FILLET_RADIUS
profile = s3d.poly([
    (inner_x, -KEYWAY_WIDTH / 2),
    (WIDTH / 2 - KEYWAY_CHAMFER, -KEYWAY_WIDTH / 2),
    (WIDTH / 2, -KEYWAY_WIDTH / 2 - KEYWAY_CHAMFER),
    (outer_x, -KEYWAY_WIDTH / 2 - KEYWAY_CHAMFER),
    (outer_x, KEYWAY_WIDTH / 2 + KEYWAY_CHAMFER),
    (WIDTH / 2, KEYWAY_WIDTH / 2 + KEYWAY_CHAMFER),
    (WIDTH / 2 - KEYWAY_CHAMFER, KEYWAY_WIDTH / 2),
    (inner_x, KEYWAY_WIDTH / 2),
])
cutter = s3d.at(s3d.extrude("Keyway cutter", profile, KEYWAY_DEPTH), z=THICKNESS / 2 - KEYWAY_DEPTH / 2)
s3d.cut(body, cutter)