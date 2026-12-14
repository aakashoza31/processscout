import sand3d as s3d

BASE_SIDE = 50.0
BASE_THICKNESS = 12.0
TOP_RADIUS = 22.0
TOP_HEIGHT = 20.0
PILOT_RADIUS = 4.0
RIM_CHAMFER = 2.0
GRIP_NOTCH_WIDTH = 6.0
GRIP_NOTCH_DEPTH = 3.0
GRIP_OFFSET = 20.0
MOUNT_HOLE_RADIUS = 3.0
MOUNT_EDGE_OFFSET = 5.0

base = s3d.extrude("Part", s3d.rect(BASE_SIDE, BASE_SIDE, chamfer=RIM_CHAMFER), BASE_THICKNESS)
top = s3d.at(s3d.cylinder("Top", TOP_RADIUS * 2, TOP_HEIGHT), z=BASE_THICKNESS)
part = s3d.join(base, top)
s3d.hole(part, PILOT_RADIUS * 2)
notches = s3d.extrude("Grip notches", s3d.rect(GRIP_NOTCH_WIDTH, GRIP_NOTCH_DEPTH), BASE_THICKNESS)
notch_frames = [s3d.Frame((GRIP_OFFSET, 0, 0)), s3d.Frame((-GRIP_OFFSET, 0, 0)), s3d.Frame((0, GRIP_OFFSET, 0)), s3d.Frame((0, -GRIP_OFFSET, 0))]
s3d.cut(part, s3d.at(notches, on=notch_frames))
mount_offset = BASE_SIDE / 2 - MOUNT_EDGE_OFFSET
s3d.hole(part, MOUNT_HOLE_RADIUS * 2, on=[s3d.Frame((mount_offset, mount_offset, 0)), s3d.Frame((-mount_offset, mount_offset, 0)), s3d.Frame((-mount_offset, -mount_offset, 0)), s3d.Frame((mount_offset, -mount_offset, 0))])