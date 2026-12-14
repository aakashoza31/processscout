import sand3d as s3d

OUTER_RADIUS = 45.0
THICKNESS = 10.0
RIM_CHAMFER = 2.0
CENTRAL_HOLE_DIAMETER = 12.0
INNER_RADIUS_CLEARANCE = 3.0
BUMP_WIDTH = 5.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
SLOT_OFFSET_RADIUS = 30.0
SLOT_OFFSET_ANGLE = 0.0
CBORE_DIAMETER = 16.0
CBORE_DEPTH = 4.0

inner_radius = CENTRAL_HOLE_DIAMETER / 2 + INNER_RADIUS_CLEARANCE
outer_chamfer_radius = OUTER_RADIUS - RIM_CHAMFER
inner_chamfer_radius = inner_radius + RIM_CHAMFER
disc = s3d.revolve("Disc", [(inner_chamfer_radius, 0.0), (inner_radius, RIM_CHAMFER), (inner_radius, THICKNESS - RIM_CHAMFER), (inner_chamfer_radius, THICKNESS), (outer_chamfer_radius, THICKNESS), (OUTER_RADIUS, THICKNESS - RIM_CHAMFER), (OUTER_RADIUS, 0.6 * THICKNESS), (OUTER_RADIUS + BUMP_WIDTH, 0.6 * THICKNESS), (OUTER_RADIUS + BUMP_WIDTH, 0.4 * THICKNESS), (OUTER_RADIUS, 0.4 * THICKNESS), (OUTER_RADIUS, RIM_CHAMFER), (outer_chamfer_radius, 0.0)])
slot = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), 3 * THICKNESS)
slot = s3d.at(slot, x=SLOT_OFFSET_RADIUS, z=-THICKNESS)
s3d.cut(disc, slot)