import sand3d as s3d

CAP_OUTER_DIA = 60.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
TOP_PLATEAU_RADIUS = 12.0
TOP_PLATEAU_HEIGHT = 6.0
THREAD_HOLE_DIA = 12.0
CSK_SCREW_DIA = 4.0
CSK_HEAD_DIA = 7.0
CSK_HEAD_DEPTH = 3.0
CHAMFER_SIZE = 1.0
LOGO_FONTSIZE = 8.0
LOGO_DEPTH = 1.0
RIB_WIDTH = 3.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = CAP_HEIGHT - TOP_PLATEAU_HEIGHT - 5.0
RIB_SPACING = 15.0

outer_radius = CAP_OUTER_DIA / 2
inner_radius = outer_radius - WALL_THICKNESS
shell_height = CAP_HEIGHT - TOP_PLATEAU_HEIGHT
shell = s3d.revolve("CapShell", [(outer_radius-CHAMFER_SIZE, 0), (outer_radius, CHAMFER_SIZE), (outer_radius, shell_height), (inner_radius, shell_height), (inner_radius, CHAMFER_SIZE), (inner_radius+CHAMFER_SIZE, 0)])
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=s3d.ring(6, inner_radius-RIB_THICKNESS/2), z=TOP_PLATEAU_HEIGHT-RIB_HEIGHT/2)
s3d.join(shell, ribs)