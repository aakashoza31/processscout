import sand3d as s3d
JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 8.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 20.0
SLOT_OFFSET = 10.0
MOUNT_HOLE_DIA = 8.0
CSK_DIA = 12.0
CSK_DEPTH = 2.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 10.0
RIB_LENGTH = JAW_LENGTH - 2 * WALL_THICKNESS
RIB_COUNT = int(RIB_LENGTH // RIB_SPACING) + 1

jaw = s3d.at(s3d.extrude("Jaw", s3d.rect(JAW_LENGTH, JAW_WIDTH, chamfer=CHAMFER_SIZE), JAW_THICKNESS), z=-JAW_THICKNESS / 2)
s3d.pocket(jaw, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=JAW_THICKNESS, on=s3d.grid(1, 2, 0, 2 * SLOT_OFFSET))
s3d.hole(jaw, MOUNT_HOLE_DIA, csk=(CSK_DIA, 90))


def rib(x):
    part = s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
    s3d.chamfer(part, CHAMFER_SIZE * 0.5, angle=30)
    return s3d.at(part, x=x, z=JAW_THICKNESS / 2)

ribs = [rib(-RIB_LENGTH / 2 + i * RIB_SPACING) for i in range(RIB_COUNT)]
s3d.join(jaw, ribs)