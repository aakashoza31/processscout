import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 50.0
PANEL_THICKNESS = 5.0
FRAME_THICKNESS = 3.0
SLAT_THICKNESS = 1.5
SLAT_SPACING = 4.0
SLAT_ANGLE = 20.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 0.8

frame = s3d.extrude("frame", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
opening = s3d.extrude("opening", s3d.rect(PANEL_WIDTH - 2 * FRAME_THICKNESS, PANEL_HEIGHT - 2 * FRAME_THICKNESS), PANEL_THICKNESS * 2)
frame = s3d.cut(frame, opening)
frame = s3d.chamfer(frame, CHAMFER_SIZE, angle=45)
usable_height = PANEL_HEIGHT - 2 * FRAME_THICKNESS
num_slats = int((usable_height + SLAT_SPACING) // (SLAT_THICKNESS + SLAT_SPACING))
start_y = -usable_height / 2 + SLAT_THICKNESS / 2 + SLAT_SPACING / 2
slat = s3d.extrude("slat", s3d.rect(PANEL_WIDTH, SLAT_THICKNESS), PANEL_THICKNESS)
slats = [s3d.at(s3d.copy(slat), y=start_y + i * (SLAT_THICKNESS + SLAT_SPACING), z=PANEL_THICKNESS / 2, rz=SLAT_ANGLE) for i in range(num_slats)]
s3d.delete(slat)
frame = s3d.join(frame, slats)
hole_points = [(-PANEL_WIDTH / 2 + MOUNT_HOLE_OFFSET, -PANEL_HEIGHT / 2 + MOUNT_HOLE_OFFSET), (PANEL_WIDTH / 2 - MOUNT_HOLE_OFFSET, -PANEL_HEIGHT / 2 + MOUNT_HOLE_OFFSET), (PANEL_WIDTH / 2 - MOUNT_HOLE_OFFSET, PANEL_HEIGHT / 2 - MOUNT_HOLE_OFFSET), (-PANEL_WIDTH / 2 + MOUNT_HOLE_OFFSET, PANEL_HEIGHT / 2 - MOUNT_HOLE_OFFSET)]
frame = s3d.hole(frame, MOUNT_HOLE_DIA, on=hole_points)