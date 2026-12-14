import sand3d as s3d
import math
OUTER_RADIUS = 40
INNER_RADIUS = 25
LENGTH = 60
FLANGE_HEIGHT = 20
FLANGE_EXTRA = 5
SPLIT_GAP = 2
LATCH_WIDTH = 8
LATCH_DEPTH = 3
FILLET_RADIUS = 1
CHAMFER_DIST = 0.5
EDGE_MARGIN = 5

CUTTER_EXTRA = CHAMFER_DIST + FILLET_RADIUS
barrel = s3d.cylinder("barrel", OUTER_RADIUS * 2, LENGTH)
flange = s3d.at(s3d.cylinder("flange", 2 * (OUTER_RADIUS + FLANGE_EXTRA), FLANGE_HEIGHT), z=(LENGTH - FLANGE_HEIGHT) / 2)
s3d.join(barrel, flange)
s3d.hole(barrel, INNER_RADIUS * 2, depth=LENGTH + 2 * CUTTER_EXTRA)
split_tool = s3d.box("split_gap", SPLIT_GAP, LENGTH + 10, 2 * OUTER_RADIUS + 20)
s3d.cut(barrel, split_tool)
latch_tool = s3d.at(s3d.box("latch_recess", LATCH_DEPTH + CUTTER_EXTRA, LATCH_WIDTH, LENGTH - 2 * EDGE_MARGIN), x=OUTER_RADIUS - LATCH_DEPTH / 2, z=(LENGTH - 2 * EDGE_MARGIN) / 2)
s3d.cut(barrel, latch_tool)
s3d.fillet(barrel, FILLET_RADIUS, edges="all")
s3d.chamfer(barrel, CHAMFER_DIST, edges="all")