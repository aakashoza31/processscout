import sand3d as s3d
ENCLOSURE_LENGTH = 80.0
ENCLOSURE_WIDTH = 50.0
ENCLOSURE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 5.0
SNAP_TAB_WIDTH = 15.0
SNAP_TAB_THICKNESS = 1.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = 8.0
inner_width = ENCLOSURE_WIDTH - 2 * WALL_THICKNESS
snap_cut_depth = WALL_THICKNESS - SNAP_TAB_THICKNESS
snap_cut_height = ENCLOSURE_HEIGHT - 2 * WALL_THICKNESS
front = s3d.at(s3d.box('front', ENCLOSURE_LENGTH, WALL_THICKNESS, ENCLOSURE_HEIGHT), y=-ENCLOSURE_WIDTH/2+WALL_THICKNESS/2)
back = s3d.at(s3d.box('back', ENCLOSURE_LENGTH, WALL_THICKNESS, ENCLOSURE_HEIGHT), y=ENCLOSURE_WIDTH/2-WALL_THICKNESS/2)
left = s3d.at(s3d.box('left', WALL_THICKNESS, inner_width, ENCLOSURE_HEIGHT), x=-ENCLOSURE_LENGTH/2+WALL_THICKNESS/2)
right = s3d.at(s3d.box('right', WALL_THICKNESS, inner_width, ENCLOSURE_HEIGHT), x=ENCLOSURE_LENGTH/2-WALL_THICKNESS/2)
base = s3d.join(front, back, left, right)
rib = s3d.at(s3d.box('rib', RIB_WIDTH, inner_width, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(base, rib)
cutter = s3d.at(s3d.box('snap_recess', SNAP_TAB_WIDTH, snap_cut_depth, snap_cut_height), y=-ENCLOSURE_WIDTH/2+snap_cut_depth/2, z=WALL_THICKNESS)
s3d.cut(base, cutter)