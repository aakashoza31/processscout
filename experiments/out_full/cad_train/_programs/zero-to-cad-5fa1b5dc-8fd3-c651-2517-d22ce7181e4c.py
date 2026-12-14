import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
HEIGHT = 30.0
WALL_THICKNESS = 3.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 5.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_SPACING = 8.0
FILLET_RADIUS = 0.5
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0

body = s3d.box("Clamp body", LENGTH, WIDTH, HEIGHT)
inner = s3d.at(s3d.box("Cavity", LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, inner)
s3d.pocket(body, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=body.face("top"))
vent_frames = [s3d.Frame((LENGTH / 2, 0, HEIGHT / 2 - SLOT_SPACING), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((LENGTH / 2, 0, HEIGHT / 2 + SLOT_SPACING), normal=(-1, 0, 0), up=(0, 0, 1))]
s3d.pocket(body, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=WALL_THICKNESS, on=vent_frames)
hole_frames = [s3d.Frame((-LENGTH / 2, -WIDTH / 2 + MOUNT_HOLE_OFFSET, HEIGHT / 2 - HEIGHT / 3), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-LENGTH / 2, -WIDTH / 2 + MOUNT_HOLE_OFFSET, HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-LENGTH / 2, -WIDTH / 2 + MOUNT_HOLE_OFFSET, HEIGHT / 2 + HEIGHT / 3), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(body, MOUNT_HOLE_DIA, on=hole_frames, depth=WALL_THICKNESS)
s3d.fillet(body, FILLET_RADIUS, edges="all")