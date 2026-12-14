import sand3d as s3d

OUTER_WIDTH = 80
OUTER_DEPTH = 50
OUTER_HEIGHT = 20
CHAMFER = 1
POCKET_DIAMETER = 30
POCKET_DEPTH = 8
THREAD_DIAMETER = 10

# Translated XY points of the five-sided source outline after its 1 mm corner chamfers.
CHAMFERED_OUTLINE = [(-40, -24), (-39, -25), (29, -25), (30.89, -24.55), (39.11, -20.45), (40, -19), (40, 24), (39, 25), (-39, 25), (-40, 24)]
base = s3d.extrude("XMountSocket", s3d.poly(CHAMFERED_OUTLINE), OUTER_HEIGHT)
s3d.hole(base, POCKET_DIAMETER, on=(-OUTER_WIDTH / 2, -OUTER_DEPTH / 2), depth=POCKET_DEPTH)
s3d.hole(base, THREAD_DIAMETER, on=(-OUTER_WIDTH / 2, -OUTER_DEPTH / 2))
bevel_tool = s3d.at(s3d.cone("BottomHoleChamfer", THREAD_DIAMETER + CHAMFER / 2, CHAMFER / 2, d2=THREAD_DIAMETER), x=-OUTER_WIDTH / 2, y=-OUTER_DEPTH / 2)
s3d.cut(base, bevel_tool)