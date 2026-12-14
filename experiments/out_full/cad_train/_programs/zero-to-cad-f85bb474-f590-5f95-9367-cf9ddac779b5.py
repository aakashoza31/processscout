import sand3d as s3d

TOTAL_LENGTH = 80.0
TOTAL_WIDTH = 40.0
BASE_THICKNESS = 8.0
RIB_WIDTH = 8.0
RIB_EXTRA_HEIGHT = 6.0
FLANGE_WIDTH = 14.0
FLANGE_LENGTH = 0.6 * TOTAL_LENGTH
FLANGE_GAP = 2.0
FLANGE_THICKNESS = RIB_EXTRA_HEIGHT
SET_SCREW_DIAMETER = 3.0
SET_SCREW_HEAD_DIAMETER = 6.0
SET_SCREW_HEAD_ANGLE = 90.0
HOLE_COUNT = 4
HOLE_EDGE_MARGIN = 12.0
MOUNT_HOLE_MARGIN = 6.0
CHAMFER_SIZE = 0.5

flange_y_offset = RIB_WIDTH / 2 + FLANGE_GAP + FLANGE_WIDTH / 2
hole_spacing = (TOTAL_LENGTH - 2 * HOLE_EDGE_MARGIN) / (HOLE_COUNT - 1)
top_z = BASE_THICKNESS + RIB_EXTRA_HEIGHT + FLANGE_THICKNESS
plate = s3d.extrude("base", s3d.rect(TOTAL_LENGTH, TOTAL_WIDTH), BASE_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, TOTAL_LENGTH), RIB_EXTRA_HEIGHT), z=BASE_THICKNESS)
flanges = [
    s3d.at(s3d.extrude("flange", s3d.rect(FLANGE_WIDTH, FLANGE_LENGTH), FLANGE_THICKNESS), y=y, z=BASE_THICKNESS + RIB_EXTRA_HEIGHT)
    for y in (-flange_y_offset, flange_y_offset)
]
s3d.join(plate, rib, flanges)
s3d.hole(plate, SET_SCREW_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, hole_spacing).move(z=top_z), csk=(SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_ANGLE))
mount_x = FLANGE_LENGTH / 2 - MOUNT_HOLE_MARGIN
mount_y = flange_y_offset
mount_frames = [s3d.Frame((x, y, top_z)) for x in (-mount_x, mount_x) for y in (-mount_y, mount_y)]
s3d.hole(plate, SET_SCREW_DIAMETER, on=mount_frames, csk=(SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_ANGLE))
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")