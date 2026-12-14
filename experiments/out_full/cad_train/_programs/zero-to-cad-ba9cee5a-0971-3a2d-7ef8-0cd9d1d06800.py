import sand3d as s3d

BASE_LENGTH = 80
BASE_HEIGHT = 60
THICKNESS = 12
FILLET_RADIUS = 3
CHAMFER_DIST = 1.5
HOLE_DIAMETER = 10
HOLE_DEPTH = THICKNESS - 2
MOUNT_HOLE_DIAMETER = 6
MOUNT_MARGIN = 10
RIB_THICKNESS = 3
RIB_HEIGHT = 15
BOSS_DIAMETER = 12
BOSS_HEIGHT = 8

face_center_y = BASE_HEIGHT / 3
base = s3d.extrude("base", s3d.poly([(-BASE_LENGTH / 2, 0), (BASE_LENGTH / 2, 0), (0, BASE_HEIGHT)]), THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="top")
s3d.chamfer(base, CHAMFER_DIST, edges="bottom")
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=(0, face_center_y))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, BASE_LENGTH - 2 * MOUNT_MARGIN).move(y=MOUNT_MARGIN))
rib_channel = s3d.at(s3d.box("rib channel", BASE_LENGTH - 2 * MOUNT_MARGIN, RIB_THICKNESS, RIB_HEIGHT + 2), x=0, y=face_center_y, z=(RIB_HEIGHT - 2) / 2)
s3d.cut(base, rib_channel)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=0, y=face_center_y, z=THICKNESS)
s3d.join(base, boss)