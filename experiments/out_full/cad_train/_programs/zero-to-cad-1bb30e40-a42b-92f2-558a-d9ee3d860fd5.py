import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 6.0
TAB_LENGTH = 15.0
TAB_WIDTH = 12.0
CIRCULAR_POCKET_DIAMETER = 30.0
CHAMFER_DISTANCE = 1.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
tabs = s3d.at(s3d.extrude("tab", s3d.rect(TAB_LENGTH, TAB_WIDTH), PLATE_THICKNESS), on=[s3d.Frame((-PLATE_WIDTH / 2 - TAB_LENGTH / 2, 0, 0)), s3d.Frame((PLATE_WIDTH / 2 + TAB_LENGTH / 2, 0, 0))])
s3d.join(plate, tabs)
s3d.hole(plate, CIRCULAR_POCKET_DIAMETER)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="plate.side")