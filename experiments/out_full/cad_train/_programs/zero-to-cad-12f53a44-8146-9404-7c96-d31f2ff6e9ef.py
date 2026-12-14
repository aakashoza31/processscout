import sand3d as s3d

LENGTH = 80
OUTER_WIDTH = 40
FLANGE_THICKNESS = 6
WEB_HEIGHT = 20
OVERALL_HEIGHT = 2 * FLANGE_THICKNESS + WEB_HEIGHT
INNER_WIDTH = OUTER_WIDTH - 2 * FLANGE_THICKNESS
INNER_HEIGHT = WEB_HEIGHT
FILLET_RADIUS = 0.8
CHAMFER_SIZE = 0.5
HOLE_DIA = 4
HOLE_COUNT = 5
END_MARGIN = 8
HOLE_SPACING = (LENGTH - 2 * END_MARGIN) / (HOLE_COUNT - 1)
RIB_WIDTH = 10
RIB_HEIGHT = 6
RIB_DEPTH = 2

result = s3d.box("result", OUTER_WIDTH, OVERALL_HEIGHT, LENGTH)
s3d.at(result, z=0)
s3d.fillet(result, FILLET_RADIUS, edges="side")
inner = s3d.box("inner_cut", INNER_WIDTH, INNER_HEIGHT, LENGTH + 2 * (FILLET_RADIUS + CHAMFER_SIZE))
s3d.cut(result, s3d.at(inner, z=-0.4))
s3d.chamfer(result, CHAMFER_SIZE, edges="top bottom", angle=30)
s3d.hole(result, HOLE_DIA, depth=OUTER_WIDTH + 2 * (FILLET_RADIUS + CHAMFER_SIZE), on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).turn(rx=90).move(y=0, z=0))
rib = s3d.box("rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, x=OUTER_WIDTH / 2 + RIB_DEPTH / 2, z=LENGTH / 2)
s3d.join(result, rib)