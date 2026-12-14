import sand3d as s3d
import math

LEAF_LENGTH = 40.0
LEAF_THICKNESS = 8.0
HINGE_RADIUS = 10.0
PROTRUSION_LENGTH = 12.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 5.0
CHAMFER_DIST = 1.0

outer_radius = HINGE_RADIUS + LEAF_LENGTH
tip_radius = outer_radius + PROTRUSION_LENGTH
half_thickness = LEAF_THICKNESS / 2
pocket_center_x = HINGE_RADIUS + LEAF_LENGTH + PROTRUSION_LENGTH / 2
pocket_height = LEAF_THICKNESS * 1.2
profile_edge_length = math.sqrt(PROTRUSION_LENGTH ** 2 + half_thickness ** 2)
chamfer_radial_offset = CHAMFER_DIST * PROTRUSION_LENGTH / profile_edge_length
chamfer_height_offset = CHAMFER_DIST * half_thickness / profile_edge_length

base = s3d.revolve("hinge_leaf", [(HINGE_RADIUS, 0), (outer_radius, 0), (tip_radius - chamfer_radial_offset, half_thickness - chamfer_height_offset), (tip_radius - chamfer_radial_offset, half_thickness + chamfer_height_offset), (outer_radius, LEAF_THICKNESS), (HINGE_RADIUS, LEAF_THICKNESS)])
pocket = s3d.box("pocket_cutter", POCKET_WIDTH, POCKET_DEPTH, pocket_height)
pocket = s3d.at(pocket, x=pocket_center_x, z=LEAF_THICKNESS / 2 - pocket_height / 2)
s3d.cut(base, pocket)