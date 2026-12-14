import sand3d as s3d

MOUNT_WIDTH = 80.0
MOUNT_HEIGHT = 100.0
BASE_THICKNESS = 8.0
HUB_RADIUS = 20.0
HUB_HEIGHT = 30.0
RIB_COUNT = 6
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 6.0
CHAMFER_SIZE = 1.0
MOUNTING_HOLE_DIA = 5.0
MOUNTING_HOLE_SPACING = 60.0
MOUNTING_HOLE_OFFSET = 20.0

base = s3d.extrude("CameraMount", s3d.rect(MOUNT_WIDTH, MOUNT_HEIGHT), BASE_THICKNESS, taper=45)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=base.face("bottom"))
s3d.hole(base, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING).move(y=MOUNTING_HOLE_OFFSET))
hub = s3d.at(s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_HEIGHT), z=BASE_THICKNESS)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, HUB_HEIGHT, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, HUB_RADIUS), z=BASE_THICKNESS - RIB_HEIGHT / 2)
s3d.join(hub, ribs)
s3d.join(base, hub)
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom", angle=30)