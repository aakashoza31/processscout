import sand3d as s3d

WIDTH = 70.0
DEPTH = 40.0
HEIGHT = 12.0
SPLIT_WIDTH = 6.0
FILLET_RADIUS = 1.5
PIN_DIAMETER = 4.0
SIDE_HOLE_OFFSET = 15.0
SIDE_HOLE_DIAMETER = 3.0
SIDE_HOLE_CBORE_DIAMETER = 5.0
SIDE_HOLE_CBORE_DEPTH = 3.0

base = s3d.box("Model", WIDTH, DEPTH, HEIGHT)
s3d.chamfer(base, FILLET_RADIUS / 2, edges="top bottom")
slot = s3d.box("Split slot", SPLIT_WIDTH, DEPTH + 4.0, HEIGHT)
slot = s3d.at(slot, z=HEIGHT / 2)
s3d.cut(base, slot)
s3d.fillet(base, 0.6 * FILLET_RADIUS, edges="side")
s3d.hole(base, PIN_DIAMETER, on=(0, 0))
side_frames = s3d.grid(2, 1, WIDTH - 2 * SIDE_HOLE_OFFSET).move(y=-DEPTH / 2)
s3d.hole(base, SIDE_HOLE_DIAMETER, on=side_frames, depth=DEPTH + 4.0, cbore=(SIDE_HOLE_CBORE_DIAMETER, SIDE_HOLE_CBORE_DEPTH))