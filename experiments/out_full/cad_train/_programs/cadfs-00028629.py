import sand3d as s3d

INNER_RADIUS = 228.6
OUTER_RADIUS = 330.2
THICKNESS = 19.05
CHAMFER_WIDTH = 5.08
SLOT_OUTER_RADIUS = 273.05
SLOT_INNER_RADIUS = 260.35
SLOT_SWEEP = 45.0
SLOT_COUNT = 4
SLOT_PHASE = 112.5

ring = s3d.extrude("Chamfered_Ring", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(ring, 2 * INNER_RADIUS)
s3d.chamfer(ring, CHAMFER_WIDTH, edges="top bottom")
slot_profile = s3d.poly([
    s3d.arc(center=(0, 0), r=SLOT_OUTER_RADIUS, start=-SLOT_SWEEP / 2, end=SLOT_SWEEP / 2),
    (SLOT_INNER_RADIUS, 0),
])
slot_tool = s3d.extrude("slot cutter", slot_profile, THICKNESS + 2 * CHAMFER_WIDTH)
slot_tool = s3d.at(slot_tool, z=-CHAMFER_WIDTH)
slots = s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, 0, start=SLOT_PHASE))
s3d.cut(ring, slots)