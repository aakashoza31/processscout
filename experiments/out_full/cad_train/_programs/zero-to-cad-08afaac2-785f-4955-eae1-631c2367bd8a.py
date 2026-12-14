import sand3d as s3d
import math

OVERALL_DIAMETER = 80.0
THICKNESS = 5.0
INNER_DIAMETER = 40.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_SPACING = 6.0
CHAMFER_BEVEL = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0

outer_radius = OVERALL_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
slot_radius = inner_radius + SLOT_SPACING
slot_diagonal = slot_radius / math.sqrt(2)
plate = s3d.cylinder("parametric_ring", OVERALL_DIAMETER, THICKNESS)
s3d.hole(plate, INNER_DIAMETER)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, outer_radius - MOUNT_HOLE_OFFSET))
s3d.chamfer(plate, CHAMFER_BEVEL, angle=30)
slot_profile = s3d.rect(SLOT_LENGTH, SLOT_WIDTH)
# Eight symmetric slot centres on one radius; all frames keep the same in-plane orientation.
slot_centres = [(slot_radius, 0), (slot_diagonal, slot_diagonal), (0, slot_radius), (-slot_diagonal, slot_diagonal), (-slot_radius, 0), (-slot_diagonal, -slot_diagonal), (0, -slot_radius), (slot_diagonal, -slot_diagonal)]
slot_frames = [s3d.Frame((x, y, THICKNESS)) for x, y in slot_centres]
s3d.pocket(plate, slot_profile, depth=THICKNESS - 0.001, on=slot_frames)