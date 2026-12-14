import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 6.0
CORNER_RADIUS = 5.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
SLOT_OFFSET = 10.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 15.0
INNER_CHAMFER = 0.5

arc_radius = math.sqrt(2) * CORNER_RADIUS / 2
box_width = BASE_LENGTH + (arc_radius - CORNER_RADIUS / 2) - CORNER_RADIUS
x_shift = box_width / 2
profile = s3d.poly([
    (-x_shift, -BASE_WIDTH / 2),
    (BASE_LENGTH - CORNER_RADIUS - x_shift, -BASE_WIDTH / 2),
    s3d.arc(center=(BASE_LENGTH - CORNER_RADIUS / 2 - x_shift, CORNER_RADIUS / 2 - BASE_WIDTH / 2), r=arc_radius, start=-135, end=45),
    (BASE_LENGTH - x_shift, BASE_WIDTH / 2),
    (-x_shift, BASE_WIDTH / 2),
])
clip = s3d.extrude("Clip", profile, BASE_THICKNESS)
s3d.pocket(clip, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=BASE_THICKNESS, on=clip.face("top").move(x=BASE_LENGTH / 2 - x_shift, y=SLOT_OFFSET + SLOT_WIDTH / 2 - BASE_WIDTH / 2))
s3d.hole(clip, MOUNT_HOLE_DIA, on=(MOUNT_HOLE_OFFSET - x_shift, 0))
s3d.chamfer(clip, INNER_CHAMFER, angle=80)