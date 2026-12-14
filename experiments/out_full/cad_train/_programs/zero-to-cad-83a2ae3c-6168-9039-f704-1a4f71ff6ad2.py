import sand3d as s3d

LENGTH = 80.0
WIDTH = 50.0
HEIGHT = 30.0
WALL = 1.5
RIB_H = 3.0
RIB_W = 5.0
RIB_PITCH = 10.0
VENT_W = 2.0
VENT_L = 10.0
VENT_PITCH = 8.0
MOUNT_D = 3.0
MOUNT_OFFSET = 5.0
CHAMFER = 0.5

RIB_ROWS = int((WIDTH - 2 * WALL) / RIB_PITCH)
INNER_LENGTH = LENGTH - 2 * WALL
INNER_WIDTH = WIDTH - 2 * WALL

case = s3d.box("Enclosure", LENGTH, WIDTH, HEIGHT)
inside = s3d.at(s3d.box("Interior cutter", INNER_LENGTH, INNER_WIDTH, HEIGHT + 2 * WALL), z=-WALL)
s3d.cut(case, inside)
s3d.chamfer(case, CHAMFER, angle=1)

rib_frames = s3d.grid(1, RIB_ROWS, 0, RIB_PITCH)
ribs = s3d.at(s3d.box("Ribs", RIB_H, RIB_W, RIB_H), on=rib_frames, x=LENGTH / 2, z=HEIGHT / 2 - RIB_H / 2)
ribs_other = s3d.at(s3d.box("Opposite ribs", RIB_H, RIB_W, RIB_H), on=rib_frames, x=-LENGTH / 2, z=HEIGHT / 2 - RIB_H / 2)
s3d.join(case, ribs, ribs_other)

mount_frames = s3d.grid(2, 1, LENGTH - 2 * MOUNT_OFFSET).move(y=-WIDTH / 2, z=HEIGHT / 2 - MOUNT_OFFSET)
s3d.hole(case, MOUNT_D, depth=WIDTH + 2 * WALL, on=mount_frames)
