import sand3d as s3d
OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 10.0
INNER_DIAMETER = 30.0
CENTRAL_HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 6.0
GROOVE_RADIUS = 38.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
CHAMFER_SIZE = 1.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_COUNT = 6
MOUNTING_HOLE_RADIUS = 34.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_LENGTH = 20.0
flange = s3d.extrude("flange", s3d.circle(OUTER_DIAMETER), FLANGE_THICKNESS - CHAMFER_SIZE)
top = s3d.at(s3d.extrude("outer bevel", s3d.circle(OUTER_DIAMETER), CHAMFER_SIZE, taper=45), z=FLANGE_THICKNESS - CHAMFER_SIZE)
s3d.join(flange, top)
s3d.hole(flange, INNER_DIAMETER, depth=FLANGE_THICKNESS)
groove = s3d.extrude("groove cutter", s3d.circle(2 * (GROOVE_RADIUS + GROOVE_WIDTH/2)), GROOVE_DEPTH)
groove = s3d.at(groove, z=FLANGE_THICKNESS - GROOVE_DEPTH)
groove_inner = s3d.extrude("groove inner", s3d.circle(2 * (GROOVE_RADIUS - GROOVE_WIDTH/2)), GROOVE_DEPTH)
groove_inner = s3d.at(groove_inner, z=FLANGE_THICKNESS - GROOVE_DEPTH)
s3d.cut(groove, groove_inner)
s3d.cut(flange, groove)
s3d.hole(flange, MOUNTING_HOLE_DIAMETER, on=s3d.ring(MOUNTING_HOLE_COUNT, MOUNTING_HOLE_RADIUS))
rib = s3d.box("radial rib", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT)
rib = s3d.at(rib, x=INNER_DIAMETER/2 + RIB_THICKNESS/2, y=-RIB_LENGTH/2, z=(FLANGE_THICKNESS-RIB_HEIGHT)/2)
s3d.join(flange, rib)