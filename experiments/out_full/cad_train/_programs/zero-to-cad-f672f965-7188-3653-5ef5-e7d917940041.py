import sand3d as s3d
import math
OUTER_DIAMETER = 50.0
INNER_DIAMETER = 40.0
HEIGHT = 30.0
WALL_THICKNESS = (OUTER_DIAMETER - INNER_DIAMETER) / 2.0
CHAMFER_SIZE = 2.0
LATCH_GROOVE_DEPTH = 2.0
LATCH_GROOVE_WIDTH = 5.0
LATCH_GROOVE_HEIGHT = 4.0
DRAIN_HOLE_DIAMETER = 6.0
DRAINAGE_Z = WALL_THICKNESS + 2.0
INNER_FILLET = 0.5
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
RIB_THICK = 2.0
body = s3d.cylinder("Part", OUTER_DIAMETER, HEIGHT)
bore = s3d.extrude("Bore", s3d.circle(INNER_DIAMETER), HEIGHT-WALL_THICKNESS+0.01)
s3d.cut(body, bore)
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=45)
groove_outer = INNER_DIAMETER-LATCH_GROOVE_WIDTH
# The groove is an annular recess in the solid top cap.
groove = s3d.tube("latch groove", groove_outer, groove_outer-2*LATCH_GROOVE_DEPTH, LATCH_GROOVE_HEIGHT)
s3d.at(groove, z=HEIGHT-LATCH_GROOVE_HEIGHT)
s3d.cut(body, groove)
s3d.hole(body, DRAIN_HOLE_DIAMETER, on=[s3d.Frame((0, OUTER_DIAMETER/2-WALL_THICKNESS/2, DRAINAGE_Z), normal=(1,0,0)), s3d.Frame((0, -(OUTER_DIAMETER/2-WALL_THICKNESS/2), DRAINAGE_Z), normal=(1,0,0))])
rib = s3d.box("rib", RIB_WIDTH, RIB_THICK, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(4, OUTER_DIAMETER/2-WALL_THICKNESS-RIB_THICK/2), z=HEIGHT-RIB_HEIGHT)
s3d.join(body, ribs)
s3d.fillet(body, INNER_FILLET, edges="top")