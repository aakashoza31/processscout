import sand3d as s3d

DISK_DIAMETER = 80
DISK_THICKNESS = 5
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_OFFSET = 30
CHAMFER_SIZE = 0.5
ENGRAVE_DEPTH = 0.2
ENGRAVE_LINE_WIDTH = 0.8
ENGRAVE_SPACING = 10
ENG_CONCENTRIC_COUNT = 3
SEAL_CAP_DIAMETER = 20
SEAL_CAP_HEIGHT = 2
SEAL_CAP_LIP_WIDTH = 2

base = s3d.cylinder("Disk", DISK_DIAMETER, DISK_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
cap = s3d.at(s3d.cylinder("Seal cap", SEAL_CAP_DIAMETER, SEAL_CAP_HEIGHT), z=DISK_THICKNESS)
s3d.pocket(cap, s3d.circle(SEAL_CAP_DIAMETER - 2 * SEAL_CAP_LIP_WIDTH), depth=SEAL_CAP_HEIGHT / 2, on=cap.face("top"))
s3d.join(base, cap)
engraving_depth = ENGRAVE_DEPTH + CHAMFER_SIZE
engraving_top = DISK_THICKNESS + SEAL_CAP_HEIGHT
engraving_tool = s3d.at(s3d.cylinder("Concentric engraving", ENG_CONCENTRIC_COUNT * ENGRAVE_SPACING * 2, engraving_depth), z=engraving_top - engraving_depth)
s3d.cut(base, engraving_tool)