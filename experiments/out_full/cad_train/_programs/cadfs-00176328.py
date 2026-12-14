import sand3d as s3d
import math

OUTER_RADIUS = 3.75
EXTRUSION_DEPTH = 2
DRAFT_ANGLE_DEGREES = 4
CHAMFER_WIDTH = 0.5
SEGMENT_COUNT = 64

outer_diameter = 2 * OUTER_RADIUS
draft_radius_reduction = EXTRUSION_DEPTH * math.tan(math.radians(DRAFT_ANGLE_DEGREES))
top_radius_before_chamfer = OUTER_RADIUS - draft_radius_reduction
chamfer_bottom_z = EXTRUSION_DEPTH - CHAMFER_WIDTH
chamfer_bottom_radius = OUTER_RADIUS - chamfer_bottom_z * math.tan(math.radians(DRAFT_ANGLE_DEGREES))
top_radius = top_radius_before_chamfer - CHAMFER_WIDTH

profile = s3d.poly([(0, 0), (OUTER_RADIUS, 0), (chamfer_bottom_radius, chamfer_bottom_z), (top_radius, EXTRUSION_DEPTH), (0, EXTRUSION_DEPTH)])
disc = s3d.revolve("DraftedChamferedDisc", profile)