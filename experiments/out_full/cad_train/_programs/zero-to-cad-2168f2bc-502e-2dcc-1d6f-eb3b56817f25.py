import sand3d as s3d

LEAF_HEIGHT = 50
LEAF_THICKNESS = 8
TIP_THICKNESS = 4
BORE_DIAMETER = 12
WALL_THICKNESS = 2
RIB_WIDTH = 10
RIB_HEIGHT = 20
RIB_CENTER = 0
CHAMFER_DIST = 0.8

base_radius = BORE_DIAMETER / 2 + WALL_THICKNESS + LEAF_THICKNESS / 2
tip_radius = BORE_DIAMETER / 2 + WALL_THICKNESS + TIP_THICKNESS / 2
half_height = LEAF_HEIGHT / 2
bore_radius = BORE_DIAMETER / 2
rib_outer_radius = base_radius + RIB_WIDTH / 2
rib_bottom = -RIB_CENTER - RIB_HEIGHT / 2
rib_top = -RIB_CENTER + RIB_HEIGHT / 2

leaf = s3d.revolve("leaf", [(base_radius, -half_height), (base_radius, rib_bottom), (rib_outer_radius, rib_bottom), (rib_outer_radius, rib_top), (base_radius, rib_top), (base_radius, half_height), (tip_radius, half_height), (tip_radius, -half_height), (bore_radius, -half_height), (bore_radius, half_height)])
s3d.transform(leaf, z=half_height)
s3d.chamfer(leaf, CHAMFER_DIST, angle=30)