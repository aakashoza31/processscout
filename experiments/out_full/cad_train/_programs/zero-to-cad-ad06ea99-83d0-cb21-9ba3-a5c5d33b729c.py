import sand3d as s3d
HANDLE_LENGTH = 80.0
HANDLE_DIAMETER = 30.0
BASE_FILLET_RADIUS = 2.0
KNURL_PITCH = 8.0
KNURL_COUNT_PER_ROW = 12
KNURL_HEIGHT = 1.5
KNURL_WIDTH = 2.0
SET_SCREW_THREAD_DIA = 5.0
SET_SCREW_DEPTH = 15.0
SET_SCREW_OFFSET = 10.0
HANDLE_RADIUS = HANDLE_DIAMETER / 2.0
KNURL_ROWS = int(HANDLE_LENGTH / KNURL_PITCH)
handle = s3d.cylinder("Handle", HANDLE_DIAMETER, HANDLE_LENGTH)
s3d.fillet(handle, BASE_FILLET_RADIUS, edges="bottom")
def knurl_row(ob, z):
    block = s3d.box("knurl", KNURL_WIDTH, KNURL_WIDTH, KNURL_HEIGHT)
    blocks = s3d.at(block, z=z, on=s3d.ring(KNURL_COUNT_PER_ROW, HANDLE_RADIUS + KNURL_HEIGHT / 2.0))
    return s3d.join(ob, blocks)
handle = knurl_row(handle, KNURL_PITCH / 2.0)
handle = knurl_row(handle, KNURL_PITCH * 1.5)
handle = knurl_row(handle, KNURL_PITCH * 2.5)
handle = knurl_row(handle, KNURL_PITCH * 3.5)
handle = knurl_row(handle, KNURL_PITCH * 4.5)
handle = knurl_row(handle, KNURL_PITCH * 5.5)
handle = knurl_row(handle, KNURL_PITCH * 6.5)
handle = knurl_row(handle, KNURL_PITCH * 7.5)
handle = knurl_row(handle, KNURL_PITCH * 8.5)
handle = knurl_row(handle, KNURL_PITCH * 9.5)
s3d.cut(handle, s3d.at(s3d.cylinder("set screw cutter", SET_SCREW_THREAD_DIA, SET_SCREW_DEPTH), y=HANDLE_RADIUS - SET_SCREW_DEPTH / 2.0, z=SET_SCREW_OFFSET, ry=90))