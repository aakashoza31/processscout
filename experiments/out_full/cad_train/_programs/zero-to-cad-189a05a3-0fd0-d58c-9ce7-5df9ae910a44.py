import sand3d as s3d

OUTER_LEN = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
POCKET_LEN = 60.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 8.0
LEAD_HOLE_DIA = 4.0
LEAD_HOLE_DEPTH = 8.0
COUNTERBORE_DIA = 10.0
COUNTERBORE_DEPTH = 5.0
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_SPACING = 20.0
TAB_LENGTH = 20.0
TAB_WIDTH = 5.0
TAB_THICKNESS = 2.0
CHAMFER_SIZE = 0.5

INNER_LEN = OUTER_LEN - 2 * WALL_THICKNESS
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS

result = s3d.box("result", OUTER_LEN, OUTER_WIDTH, OUTER_HEIGHT)
s3d.pocket(result, s3d.rect(INNER_LEN, INNER_WIDTH), depth=OUTER_HEIGHT - WALL_THICKNESS, on=result.face("top"))
s3d.hole(result, LEAD_HOLE_DIA, depth=LEAD_HOLE_DEPTH, on=result.face("bottom"))
mount_frames = [s3d.Frame((x, y, OUTER_HEIGHT / 2), normal=(1, 0, 0)) for x in (OUTER_LEN / 2, -OUTER_LEN / 2) for y in (MOUNT_HOLE_SPACING / 2, -MOUNT_HOLE_SPACING / 2)]
s3d.hole(result, MOUNT_HOLE_DIA, on=mount_frames)
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_THICKNESS), z=OUTER_HEIGHT)
s3d.join(result, tab)
s3d.chamfer(result, CHAMFER_SIZE, angle=30)