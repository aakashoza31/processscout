import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CENTRAL_HOLE_DIAMETER = 20.0
TAB_LENGTH = 18.0
TAB_WIDTH = 12.0
FILLET_RADIUS = 1.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = TAB_WIDTH / 2 - 2.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")

def tab(w, d, x, y):
    ob = s3d.extrude("tab", s3d.rect(w, d), PLATE_THICKNESS)
    s3d.chamfer(ob, CHAMFER_SIZE, edges="top")
    return s3d.at(ob, x=x, y=y, z=PLATE_THICKNESS / 2)

tabs = [
    tab(TAB_WIDTH, TAB_LENGTH, 0, PLATE_WIDTH / 2 + TAB_LENGTH / 2),
    tab(TAB_WIDTH, TAB_LENGTH, 0, -(PLATE_WIDTH / 2 + TAB_LENGTH / 2)),
    tab(TAB_LENGTH, TAB_WIDTH, PLATE_LENGTH / 2 + TAB_LENGTH / 2, 0),
    tab(TAB_LENGTH, TAB_WIDTH, -(PLATE_LENGTH / 2 + TAB_LENGTH / 2), 0),
]
s3d.join(plate, tabs)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
frames = [
    s3d.Frame(( -MOUNT_HOLE_OFFSET, PLATE_WIDTH / 2 + TAB_LENGTH / 2, PLATE_THICKNESS), normal=(0, 1, 0)),
    s3d.Frame(( MOUNT_HOLE_OFFSET, PLATE_WIDTH / 2 + TAB_LENGTH / 2, PLATE_THICKNESS), normal=(0, 1, 0)),
    s3d.Frame(( -MOUNT_HOLE_OFFSET, -(PLATE_WIDTH / 2 + TAB_LENGTH / 2), PLATE_THICKNESS), normal=(0, 1, 0)),
    s3d.Frame(( MOUNT_HOLE_OFFSET, -(PLATE_WIDTH / 2 + TAB_LENGTH / 2), PLATE_THICKNESS), normal=(0, 1, 0)),
    s3d.Frame((PLATE_LENGTH / 2 + TAB_LENGTH / 2, -MOUNT_HOLE_OFFSET, PLATE_THICKNESS), normal=(1, 0, 0)),
    s3d.Frame((PLATE_LENGTH / 2 + TAB_LENGTH / 2, MOUNT_HOLE_OFFSET, PLATE_THICKNESS), normal=(1, 0, 0)),
    s3d.Frame((-(PLATE_LENGTH / 2 + TAB_LENGTH / 2), -MOUNT_HOLE_OFFSET, PLATE_THICKNESS), normal=(1, 0, 0)),
    s3d.Frame((-(PLATE_LENGTH / 2 + TAB_LENGTH / 2), MOUNT_HOLE_OFFSET, PLATE_THICKNESS), normal=(1, 0, 0)),
]
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=frames)