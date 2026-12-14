import sand3d as s3d
WEB_WIDTH = 80
WEB_HEIGHT = 30
WEB_THICKNESS = 8
RIB_THICKNESS = 2
RIB_HEIGHT = 20
RIB_WIDTH = 60
HOLE_DIAMETER = 9
HOLE_DEPTH = 6
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_OFFSET = 10
CHAMFER_DIST = 0.5
CUTOUT_DIA = 6

base = s3d.extrude("Base", s3d.rect(WEB_WIDTH, WEB_HEIGHT, chamfer=CHAMFER_DIST), WEB_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, chamfer=CHAMFER_DIST), RIB_THICKNESS), z=-RIB_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, WEB_THICKNESS)).offset(-HOLE_DEPTH))
s3d.hole(base, CUTOUT_DIA, depth=WEB_THICKNESS, on=(0, 0))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, WEB_WIDTH - 2 * MOUNT_HOLE_OFFSET))