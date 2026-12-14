import sand3d as s3d
OUTER_DIAMETER = 60.0
WALL_THICKNESS = 2.0
HEIGHT = 40.0
RIB_HEIGHT = 15.0
RIB_EXTRA = 5.0
CHAMFER_SIZE = 0.5
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
TAB_THICKNESS = 3.0
shell_profile = [(30, 0), (30, 25), (34.83, 39.5), (34.5, 40), (28.5, 40), (28, 39.5), (28, 0)]
shell = s3d.revolve("revolved_shell", shell_profile)
tab = s3d.at(s3d.box("tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=30, z=15)
s3d.join(shell, tab)