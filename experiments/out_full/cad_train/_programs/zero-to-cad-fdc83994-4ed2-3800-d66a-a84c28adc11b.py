import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 20.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 4.0
CHAMFER_DISTANCE = 1.0
profile = s3d.poly([(-PLATE_WIDTH / 2, -PLATE_HEIGHT / 2), (PLATE_WIDTH / 2, -PLATE_HEIGHT / 2), (PLATE_WIDTH / 2, PLATE_HEIGHT / 2 - TAB_HEIGHT), (TAB_WIDTH / 2, PLATE_HEIGHT / 2 - TAB_HEIGHT), (TAB_WIDTH / 2, PLATE_HEIGHT / 2), (-TAB_WIDTH / 2, PLATE_HEIGHT / 2), (-TAB_WIDTH / 2, PLATE_HEIGHT / 2 - TAB_HEIGHT), (-PLATE_WIDTH / 2, PLATE_HEIGHT / 2 - TAB_HEIGHT)])
plate = s3d.extrude("plate", profile, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[s3d.Frame((-HOLE_OFFSET_X, 0, 0)), s3d.Frame((HOLE_OFFSET_X, 0, 0))])
plate_area = PLATE_WIDTH * (PLATE_HEIGHT - TAB_HEIGHT)
tab_area = TAB_WIDTH * TAB_HEIGHT
pocket_center_y = (plate_area * (-(PLATE_HEIGHT - TAB_HEIGHT) / 2) + tab_area * (PLATE_HEIGHT / 2 - TAB_HEIGHT / 2)) / (plate_area + tab_area)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=plate.face("bottom").move(y=-pocket_center_y))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom")