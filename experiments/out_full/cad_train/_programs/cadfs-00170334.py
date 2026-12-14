import sand3d as s3d

WIDTH = 70.0
DEPTH = 70.0
HEIGHT = 70.0
WALL = 3.0
SMALL_HOLE_RADIUS = 2.05
SLOT_DEPTH = 0.8
SIDE_SLOT_WIDTH = 4.5
SIDE_SLOT_HEIGHT = 48.4
BOTTOM_CUT_DEPTH = 4.6

body = s3d.box("enclosure", WIDTH, DEPTH, HEIGHT)
cavity = s3d.at(s3d.box("interior", WIDTH, DEPTH-2*WALL, HEIGHT-2*WALL), x=WALL/2, z=WALL)
s3d.cut(body, cavity)
side_slot = s3d.at(s3d.box("side_slot", SIDE_SLOT_WIDTH, WALL*2, SIDE_SLOT_HEIGHT), x=27.75, y=-DEPTH/2, z=HEIGHT/2-SIDE_SLOT_HEIGHT/2)
s3d.cut(body, side_slot)
edge_slot = s3d.at(s3d.box("edge_slot", WALL*2, DEPTH-2*WALL, BOTTOM_CUT_DEPTH), x=WIDTH/2-WALL/2)
s3d.cut(body, edge_slot)
s3d.hole(body, SMALL_HOLE_RADIUS*2, on=(-2.89,24.2), depth=WALL)
