import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
THICKNESS = 10.0
INNER_CHAMFER = 1.0
SLOT_WIDTH = 8.0
SLOT_DEPTH_AXIAL = 4.0
BOLT_HOLE_DIAMETER = 5.0
SLOT_COUNT = 6
OUTER_CHAMFER = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
mid_radius = (inner_radius + outer_radius) / 2

ring = s3d.tube("annular base", OUTER_DIAMETER, INNER_DIAMETER, THICKNESS)
pocket_tool = s3d.extrude("inner rim pocket", s3d.rect(INNER_CHAMFER * 2, INNER_CHAMFER), INNER_CHAMFER)
pocket_tool = s3d.at(pocket_tool, x=inner_radius + (outer_radius - inner_radius) / 2, z=THICKNESS - INNER_CHAMFER)
ring = s3d.cut(ring, pocket_tool)

slot_tool = s3d.extrude("radial blind slot", s3d.rect(SLOT_WIDTH, SLOT_DEPTH_AXIAL), SLOT_DEPTH_AXIAL)
slot_tool = s3d.at(slot_tool, z=THICKNESS - SLOT_DEPTH_AXIAL)
slots = s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, outer_radius - SLOT_DEPTH_AXIAL / 2))
ring = s3d.cut(ring, slots)

ring = s3d.hole(ring, BOLT_HOLE_DIAMETER, on=s3d.ring(4, mid_radius, start=30))
ring = s3d.chamfer(ring, OUTER_CHAMFER, angle=30)
