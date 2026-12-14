import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
BASE_THICKNESS = 5.0
WALL_THICKNESS = 4.0
LIP_THICKNESS = 2.0
LIP_HEIGHT = 5.0
THREAD_PITCH = 2.5
THREAD_PROFILE_WIDTH = THREAD_PITCH * 0.6
THREAD_PROFILE_HEIGHT = THREAD_PITCH * 0.5
CHAMFER_DISTANCE = 1.0
VENT_HOLE_DIAMETER = 5.0
CENTER_BORE_RADIUS = 5.0
TAB_WIDTH = 6.0
TAB_HEIGHT = 4.0
TAB_LENGTH = 12.0

outer_radius = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
shell = s3d.revolve("CapShell", [(inner_radius + CHAMFER_DISTANCE, 0), (inner_radius, CHAMFER_DISTANCE), (inner_radius, CAP_HEIGHT - LIP_HEIGHT), (inner_radius + LIP_THICKNESS, CAP_HEIGHT - LIP_HEIGHT), (inner_radius + LIP_THICKNESS, CAP_HEIGHT), (outer_radius, CAP_HEIGHT), (outer_radius, CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, 0)])
tab = s3d.box("MountingTab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT)
tab = s3d.at(tab, x=outer_radius - WALL_THICKNESS / 2 + TAB_LENGTH / 2, y=CAP_HEIGHT / 2, z=0)
s3d.join(shell, tab)