import sand3d as s3d

TOTAL_LENGTH = 70
OUTER_DIA = 30
BORE_ENTRY_DIA = 12
BORE_EXIT_DIA = 6
BORE_START = 10
BORE_LENGTH = 55
FILLET_RADIUS = 2
THREAD_HOLE_DIA = 6
THREAD_HOLE_OFFSET = 12
THREAD_HOLE_DEPTH = 20
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_SPACING = 20
RIB_WIDTH = 6
RIB_THICKNESS = 4
RIB_HEIGHT = 8
POCKET_WIDTH = 10
POCKET_DEPTH = 5
POCKET_HEIGHT = 8

body = s3d.cylinder("Bracket", OUTER_DIA, TOTAL_LENGTH)
s3d.fillet(body, FILLET_RADIUS, edges="bottom")
bore = s3d.at(s3d.cone("Tapered bore", BORE_ENTRY_DIA, BORE_LENGTH, d2=BORE_EXIT_DIA), z=BORE_START)
s3d.cut(body, bore)
thread_hole = s3d.at(s3d.cylinder("Thread hole", THREAD_HOLE_DIA, THREAD_HOLE_DEPTH), x=OUTER_DIA / 2 - THREAD_HOLE_OFFSET + THREAD_HOLE_DEPTH / 2, y=0, z=BORE_START + BORE_LENGTH / 2, ry=90)
s3d.cut(body, thread_hole)
mount_tools = s3d.at(s3d.cylinder("Mount hole", MOUNT_HOLE_DIA, TOTAL_LENGTH + 2), on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING), z=0)
s3d.cut(body, mount_tools)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), y=-RIB_HEIGHT / 2, z=BORE_START + BORE_LENGTH / 2)
s3d.join(body, rib)
pocket = s3d.at(s3d.box("Pocket", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=OUTER_DIA / 2 - POCKET_DEPTH / 2, z=TOTAL_LENGTH / 4 - POCKET_HEIGHT / 2)
s3d.cut(body, pocket)