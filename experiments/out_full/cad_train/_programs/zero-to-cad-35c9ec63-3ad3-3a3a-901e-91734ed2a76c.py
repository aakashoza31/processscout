import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
BEARING_RADIUS = 12.0
BEARING_DEPTH = 12.0
TUBE_HOLE_DIA = 6.0
TUBE_OFFSET_X = 20.0
MOUNT_HOLE_DIA = 8.0
MOUNT_HOLE_SPACING = 30.0
FILLET_RADIUS = 0.5
RIB_HEIGHT = 5.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0
CORNER_RADIUS = 4.0
TAB_HEIGHT = 8.0

base = s3d.extrude("Part", s3d.poly([
    (-BLOCK_LENGTH / 2, -BLOCK_WIDTH / 2),
    (BLOCK_LENGTH / 2, -BLOCK_WIDTH / 2),
    (BLOCK_LENGTH / 2, BLOCK_WIDTH / 2 - TAB_HEIGHT),
    s3d.arc(through=(BLOCK_LENGTH / 2 + CORNER_RADIUS, BLOCK_WIDTH / 2), to=(BLOCK_LENGTH / 2 - TAB_HEIGHT, BLOCK_WIDTH / 2)),
    (-BLOCK_LENGTH / 2 + TAB_HEIGHT, BLOCK_WIDTH / 2),
    s3d.arc(through=(-BLOCK_LENGTH / 2 - CORNER_RADIUS, BLOCK_WIDTH / 2), to=(-BLOCK_LENGTH / 2, BLOCK_WIDTH / 2 - TAB_HEIGHT)),
],), BLOCK_HEIGHT)
s3d.hole(base, BEARING_RADIUS * 2, depth=BEARING_DEPTH, on=(0, 0))
s3d.hole(base, TUBE_HOLE_DIA, on=(TUBE_OFFSET_X, 0))
mount_frames = [s3d.Frame((0, -MOUNT_HOLE_SPACING / 2, BLOCK_HEIGHT / 2), normal=(1, 0, 0), up=(0, 1, 0)), s3d.Frame((0, MOUNT_HOLE_SPACING / 2, BLOCK_HEIGHT / 2), normal=(1, 0, 0), up=(0, 1, 0))]
s3d.hole(base, MOUNT_HOLE_DIA, on=mount_frames)
s3d.fillet(base, FILLET_RADIUS, edges="side")
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, RIB_SPACING, RIB_HEIGHT), on=[s3d.Frame((0, -RIB_SPACING / 2, BLOCK_HEIGHT)), s3d.Frame((0, RIB_SPACING / 2, BLOCK_HEIGHT))])
s3d.join(base, ribs)