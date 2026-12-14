import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 12.0
CENTRAL_HOLE_DIAMETER = 20.0
TAB_WIDTH = 12.0
TAB_DEPTH = 6.0
TAB_HEIGHT = 4.0
TAB_SPACING = 8.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_DISTANCE = 2.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 8.0
RIB_OFFSET = 15.0

plate = s3d.extrude("Base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_DISTANCE), BLOCK_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, BLOCK_LENGTH - 2 * MOUNT_HOLE_OFFSET, BLOCK_WIDTH - 2 * MOUNT_HOLE_OFFSET))

TAB_RADIUS = CENTRAL_HOLE_DIAMETER / 2 + TAB_SPACING

def tab(x, y):
    return s3d.at(s3d.extrude("Tab", s3d.rect(TAB_WIDTH, TAB_DEPTH, chamfer=CHAMFER_DISTANCE), TAB_HEIGHT), x=x, y=y, z=BLOCK_THICKNESS)

tabs = [tab(0, TAB_RADIUS), tab(0, -TAB_RADIUS), tab(TAB_RADIUS, 0), tab(-TAB_RADIUS, 0)]
s3d.join(plate, tabs)

def rib(x, y):
    return s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_WIDTH, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT), x=x, y=y, z=-RIB_HEIGHT)

ribs = [rib(0, RIB_OFFSET), rib(0, -RIB_OFFSET), rib(RIB_OFFSET, 0), rib(-RIB_OFFSET, 0)]
s3d.join(plate, ribs)