import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_HEIGHT = 20.0
WALL_THICKNESS = 4.0
CHAMFER_DIST = 1.0
LATCH_WIDTH = 20.0
LATCH_HEIGHT = 10.0
LATCH_DEPTH = 2.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 15.0
HOLE_DIAMETER = 4.0
HOLE_EDGE_OFFSET = 10.0

body = s3d.box("Cover", COVER_LENGTH, COVER_WIDTH, COVER_HEIGHT)
s3d.chamfer(body, CHAMFER_DIST)
cavity = s3d.box("Cavity", COVER_LENGTH - 2 * WALL_THICKNESS, COVER_WIDTH - 2 * WALL_THICKNESS, COVER_HEIGHT)
cavity = s3d.at(cavity, z=-2)
s3d.cut(body, cavity)
rib = s3d.box("Interior rib", RIB_WIDTH, RIB_THICKNESS, COVER_HEIGHT - WALL_THICKNESS)
rib = s3d.at(rib, z=2)
ribs = s3d.at(rib, on=[s3d.Frame((0, -18.5, 0)), s3d.Frame((0, -3.5, 0)), s3d.Frame((0, 11.5, 0))])
s3d.join(body, ribs)
latch = s3d.box("Latch cutter", LATCH_DEPTH + WALL_THICKNESS, LATCH_WIDTH, LATCH_HEIGHT)
latch = s3d.at(latch, x=39, z=5)
s3d.cut(body, latch)
s3d.hole(body, HOLE_DIAMETER, on=[s3d.Frame((-10, 0, 10), normal=(0, 1, 0)), s3d.Frame((0, 0, 10), normal=(0, 1, 0)), s3d.Frame((10, 0, 10), normal=(0, 1, 0))])