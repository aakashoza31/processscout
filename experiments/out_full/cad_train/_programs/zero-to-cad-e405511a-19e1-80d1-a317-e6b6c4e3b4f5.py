import sand3d as s3d

OUTER_DIA = 70.0
WALL_THICKNESS = 4.0
TOTAL_HEIGHT = 30.0
SNAP_FIT_THICKNESS = 2.0
SNAP_FIT_HEIGHT = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 1.5
POCKET_WIDTH = 10.0
POCKET_DEPTH = 8.0
EDGE_RELIEF_RADIUS = 0.8

outer_radius = OUTER_DIA / 2
inner_radius = outer_radius - WALL_THICKNESS
snap_start_z = TOTAL_HEIGHT - SNAP_FIT_HEIGHT
rib_z_offset = TOTAL_HEIGHT * 0.3
pocket_z_center = TOTAL_HEIGHT - POCKET_WIDTH / 2
boolean_clearance = WALL_THICKNESS / 1000

base = s3d.cylinder("base", OUTER_DIA, snap_start_z)
lip = s3d.at(s3d.cylinder("snap lip", OUTER_DIA + 2 * SNAP_FIT_THICKNESS, SNAP_FIT_HEIGHT), z=snap_start_z)
s3d.join(base, lip)
s3d.hole(base, 2 * inner_radius, depth=TOTAL_HEIGHT + 2 * boolean_clearance)
rib = s3d.at(s3d.box("internal rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=inner_radius - RIB_THICKNESS / 2, z=rib_z_offset - RIB_HEIGHT / 2)
s3d.join(base, rib)
pocket = s3d.at(s3d.box("clearance pocket", POCKET_DEPTH + boolean_clearance, POCKET_WIDTH, POCKET_WIDTH), x=inner_radius - POCKET_DEPTH / 2 + boolean_clearance / 2, z=pocket_z_center - POCKET_WIDTH / 2)
s3d.cut(base, pocket)