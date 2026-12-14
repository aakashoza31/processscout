import sand3d as s3d
OUTER_RADIUS = 45
WALL_THICKNESS = 5
HEIGHT = 20
CENTRAL_CLEARANCE_DIAMETER = 15
SNAP_TAB_WIDTH = 8
SNAP_TAB_HEIGHT = 10
CHAMFER_SIZE = 0.8
RIB_WIDTH = 20
RIB_HEIGHT = 6
RIB_BASE_Z = 4
base = s3d.at(s3d.cylinder("Base", 2 * OUTER_RADIUS, HEIGHT), x=-5.25)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), HEIGHT - 2 * WALL_THICKNESS), x=-5.25, z=WALL_THICKNESS)
s3d.cut(base, cavity)
s3d.hole(base, CENTRAL_CLEARANCE_DIAMETER)
tab_length = SNAP_TAB_WIDTH + WALL_THICKNESS
tab = s3d.at(s3d.box("Snap tab", tab_length, WALL_THICKNESS, SNAP_TAB_HEIGHT), x=OUTER_RADIUS - WALL_THICKNESS/2 + tab_length/2 - 5.25, z=HEIGHT/2 - SNAP_TAB_HEIGHT/2)
s3d.join(base, tab)
rib_length = WALL_THICKNESS + 1
rib = s3d.at(s3d.box("Rib", rib_length, WALL_THICKNESS, RIB_HEIGHT), x=(OUTER_RADIUS-WALL_THICKNESS)-WALL_THICKNESS/2 + rib_length/2 - 5.25, z=RIB_BASE_Z-RIB_HEIGHT/2)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)