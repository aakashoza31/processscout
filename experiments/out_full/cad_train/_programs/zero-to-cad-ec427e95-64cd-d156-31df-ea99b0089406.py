import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
HEIGHT = 20.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 5.0
RIB_SPACING = 10.0
RIB_COUNT = 3
COUNTERBORE_DIA = 12.0
COUNTERBORE_DEPTH = 6.0
THROUGH_HOLE_DIA = 6.0
HOLE_OFFSET = 20.0
CHAMFER_SIZE = 2.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 4.0
POCKET_CIRCLE_DIA = 6.0

base = s3d.at(s3d.box("base", WIDTH, LENGTH, HEIGHT), x=-2)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_WIDTH)
ribs = s3d.at(rib, x=WIDTH / 2 - 2, z=HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(1, RIB_COUNT, 0, RIB_SPACING))
s3d.join(base, ribs)

cutter_depth = HEIGHT + RIB_WIDTH
pocket = s3d.box("pocket_tool", POCKET_WIDTH, POCKET_WIDTH, cutter_depth)
core = s3d.cylinder("pocket_core", POCKET_CIRCLE_DIA, cutter_depth)
s3d.cut(pocket, core)
pocket = s3d.at(pocket, x=-2, z=HEIGHT / 2 - POCKET_DEPTH - cutter_depth)
s3d.cut(base, pocket)

hole_y = HOLE_OFFSET - LENGTH / 2
s3d.hole(base, THROUGH_HOLE_DIA, on=(-2, hole_y), cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))