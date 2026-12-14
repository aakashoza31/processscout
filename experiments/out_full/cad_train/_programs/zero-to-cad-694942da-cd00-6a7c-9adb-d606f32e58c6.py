import sand3d as s3d

PLATE_SIZE = 80
PLATE_THICKNESS = 8
CENTRAL_BORE_DIAMETER = 30
BEARING_POCKET_DIAMETER = 45
BEARING_POCKET_DEPTH = 2
CLEARANCE_HOLE_DIAMETER = 6
HOLE_OFFSET_RADIUS = 25
CHAMFER_DISTANCE = 1
FILLET_RADIUS = 2
TAB_WIDTH = 10
TAB_LENGTH = 20
TAB_HOLE_DIAMETER = CLEARANCE_HOLE_DIAMETER + 2
TAB_HOLE_DEPTH = TAB_LENGTH + PLATE_SIZE

plate = s3d.extrude("plate", s3d.rect(PLATE_SIZE, PLATE_SIZE, r=FILLET_RADIUS), PLATE_THICKNESS)
plate = s3d.at(plate, z=PLATE_THICKNESS/2)
s3d.hole(plate, CENTRAL_BORE_DIAMETER, depth=PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(BEARING_POCKET_DIAMETER), depth=BEARING_POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(8, HOLE_OFFSET_RADIUS).move(z=PLATE_THICKNESS/2))

def tab(x, y, rz=0):
    piece = s3d.box("tab", TAB_LENGTH, TAB_WIDTH, PLATE_THICKNESS)
    return s3d.at(piece, x=x, y=y, z=0, rz=rz)

tabs = [tab(PLATE_SIZE/2 + TAB_LENGTH/2, 0), tab(-PLATE_SIZE/2 - TAB_LENGTH/2, 0), tab(0, PLATE_SIZE/2 + TAB_LENGTH/2, 90), tab(0, -PLATE_SIZE/2 - TAB_LENGTH/2, 90)]
s3d.join(plate, tabs)
tab_hole_frames = [s3d.Frame((PLATE_SIZE/2 + TAB_LENGTH, 0, PLATE_THICKNESS/2), normal=(1, 0, 0)), s3d.Frame((-PLATE_SIZE/2 - TAB_LENGTH, 0, PLATE_THICKNESS/2), normal=(-1, 0, 0)), s3d.Frame((0, PLATE_SIZE/2 + TAB_LENGTH, PLATE_THICKNESS/2), normal=(0, 1, 0)), s3d.Frame((0, -PLATE_SIZE/2 - TAB_LENGTH, PLATE_THICKNESS/2), normal=(0, -1, 0))]
s3d.hole(plate, TAB_HOLE_DIAMETER, depth=TAB_HOLE_DEPTH, on=tab_hole_frames)