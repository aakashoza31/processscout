import sand3d as s3d

KNOB_OUTER_DIA = 60.0
KNOB_HEIGHT = 30.0
SHAFT_DIA = 20.0
SHAFT_HEIGHT = 10.0
SOCKET_SIZE = 12.0
SOCKET_DEPTH = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0
CHAMFER_SIZE = 1.0

knob = s3d.cylinder("Knob", SHAFT_DIA, SHAFT_HEIGHT)
body = s3d.at(s3d.cylinder("Body", KNOB_OUTER_DIA, KNOB_HEIGHT - SHAFT_HEIGHT), z=SHAFT_HEIGHT)
s3d.join(knob, body)
socket = s3d.at(s3d.extrude("Socket cutter", s3d.rect(SOCKET_SIZE, SOCKET_SIZE, chamfer=CHAMFER_SIZE), SOCKET_DEPTH), z=KNOB_HEIGHT - SOCKET_DEPTH)
s3d.cut(knob, socket)
s3d.hole(knob, MOUNT_HOLE_DIA, on=[s3d.Frame((MOUNT_HOLE_OFFSET, 0, KNOB_HEIGHT / 2), normal=(0, -1, 0)), s3d.Frame((-MOUNT_HOLE_OFFSET, 0, KNOB_HEIGHT / 2), normal=(0, -1, 0))])