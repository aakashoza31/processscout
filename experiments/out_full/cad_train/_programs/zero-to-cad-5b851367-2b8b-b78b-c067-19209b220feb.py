import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 10.0
CENTRAL_HOLE_DIAMETER = 20.0
RAISED_ANNULUS_OUTER_DIAMETER = 40.0
RAISED_ANNULUS_HEIGHT = 4.0
CLEARANCE_GROOVE_WIDTH = 6.0
CLEARANCE_GROOVE_DEPTH = 2.0
RIM_CHAMFER = 1.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_OFFSET_RADIUS = 30.0
MOUNTING_HOLE_COUNT = 4

base = s3d.cylinder("base", OUTER_DIAMETER, PLATE_THICKNESS)
groove_profile = s3d.circle(RAISED_ANNULUS_OUTER_DIAMETER + 2 * CLEARANCE_GROOVE_WIDTH)
groove_inner = s3d.circle(RAISED_ANNULUS_OUTER_DIAMETER)
groove = s3d.extrude("groove", groove_profile, CLEARANCE_GROOVE_DEPTH)
groove = s3d.cut(groove, s3d.extrude("groove core", groove_inner, CLEARANCE_GROOVE_DEPTH))
groove = s3d.at(groove, z=PLATE_THICKNESS - CLEARANCE_GROOVE_DEPTH)
s3d.cut(base, groove)

raised = s3d.cylinder("raised annulus", RAISED_ANNULUS_OUTER_DIAMETER, RAISED_ANNULUS_HEIGHT)
raised = s3d.at(raised, z=PLATE_THICKNESS)
s3d.hole(raised, CENTRAL_HOLE_DIAMETER)
rectangle = s3d.box("sketch rectangle", RAISED_ANNULUS_OUTER_DIAMETER * 0.6, RAISED_ANNULUS_HEIGHT * 2, RAISED_ANNULUS_HEIGHT)
rectangle = s3d.at(rectangle, z=PLATE_THICKNESS)
s3d.join(raised, rectangle)
s3d.join(base, raised)
s3d.hole(base, MOUNTING_HOLE_DIAMETER, on=s3d.ring(MOUNTING_HOLE_COUNT, MOUNTING_HOLE_OFFSET_RADIUS))
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(base, RIM_CHAMFER, angle=45)
