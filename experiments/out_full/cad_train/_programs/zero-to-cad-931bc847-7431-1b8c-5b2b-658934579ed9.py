import sand3d as s3d
OUTER_DIAMETER = 60.0
WALL_THICKNESS = 2.0
CAP_HEIGHT = 30.0
LIP_HEIGHT = 4.0
LIP_EXTENSION = 2.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 20.0
RIB_OFFSET_FROM_TOP = 5.0
CHAMFER_SIZE = 0.5
TAB_HEIGHT = 10.0
TAB_WIDTH = 8.0
TAB_THICKNESS = 4.0
POCKET_WIDTH = 6.0
POCKET_HEIGHT = 6.0
POCKET_DEPTH = 2.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
lip_outer_radius = outer_radius + LIP_EXTENSION
rib_base_y = CAP_HEIGHT - RIB_OFFSET_FROM_TOP - RIB_HEIGHT
body = s3d.revolve("cap", [(inner_radius, 0), (lip_outer_radius, 0), (lip_outer_radius, LIP_HEIGHT), (outer_radius, LIP_HEIGHT), (outer_radius, CAP_HEIGHT), (0, CAP_HEIGHT), (0, CAP_HEIGHT-WALL_THICKNESS), (inner_radius, CAP_HEIGHT-WALL_THICKNESS), (inner_radius, 0)])
rib = s3d.revolve("inner_rib", [(inner_radius, rib_base_y), (inner_radius+RIB_THICKNESS, rib_base_y), (inner_radius+RIB_THICKNESS, rib_base_y+RIB_HEIGHT), (inner_radius, rib_base_y+RIB_HEIGHT)])
s3d.join(body, rib)
tab = s3d.at(s3d.box("top_tab", TAB_HEIGHT, TAB_WIDTH, TAB_THICKNESS), z=CAP_HEIGHT)
s3d.join(body, tab)
pocket = s3d.at(s3d.box("tab_pocket", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=TAB_HEIGHT/2-POCKET_DEPTH/2, z=CAP_HEIGHT+TAB_THICKNESS/2)
s3d.cut(body, pocket)
s3d.chamfer(body, CHAMFER_SIZE, edges="all", angle=30)
