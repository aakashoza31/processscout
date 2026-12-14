import sand3d as s3d

OUTER_HALF = 20
SLOT_HALF_WIDTH = 5
SLOT_DEPTH = 5
EXTRUSION_DEPTH = 840
EXTRUSION_OFFSET = 25

outer_size = 2 * OUTER_HALF
profile_z_min = -EXTRUSION_OFFSET
profile_z_max = profile_z_min + EXTRUSION_DEPTH
profile_center_z = (profile_z_min + profile_z_max) / 2

part = s3d.extrude("Extruded_Profile", s3d.rect(outer_size, outer_size), EXTRUSION_DEPTH)
part = s3d.at(part, z=profile_z_min)
diamond = s3d.extrude("Diamond_Cutter", s3d.polygon(4, 2 * SLOT_HALF_WIDTH), EXTRUSION_DEPTH + 2 * SLOT_DEPTH)
diamond = s3d.at(diamond, z=profile_z_min - SLOT_DEPTH, rz=45)
s3d.cut(part, diamond)