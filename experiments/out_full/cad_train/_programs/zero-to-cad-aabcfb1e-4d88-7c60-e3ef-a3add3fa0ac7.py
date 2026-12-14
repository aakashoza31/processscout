import sand3d as s3d

WIDTH = 80.0
DEPTH = 50.0
THICKNESS = 5.0
RIB_INSET = 10.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 4.0
ROW_SPACING = 12.0
COL_SPACING = 18.0
HOLE_MARGIN = 6.0
CHAMFER_EDGE = 0.5

bottom = s3d.extrude("bevel base", s3d.rect(WIDTH - 2 * CHAMFER_EDGE, DEPTH - 2 * CHAMFER_EDGE), CHAMFER_EDGE, taper=-45)
upper = s3d.at(s3d.box("upper plate", WIDTH, DEPTH, THICKNESS - CHAMFER_EDGE), z=CHAMFER_EDGE)
base = s3d.join(bottom, upper)
rib = s3d.at(s3d.box("rib", WIDTH - 2 * RIB_INSET, RIB_HEIGHT, RIB_THICKNESS), z=THICKNESS)
s3d.join(base, rib)
hole_frames = s3d.grid(4, 2, COL_SPACING, ROW_SPACING).move(x=3, y=-3)
s3d.hole(base, HOLE_DIAMETER, on=hole_frames)