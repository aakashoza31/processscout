import sand3d as s3d
LENGTH = 100.0
HEIGHT = 40.0
WIDTH = 80.0
WALL_THICKNESS = 1.5
CHAMFER_DISTANCE = 0.8
TAB_HEIGHT = 10.0
TAB_WIDTH = 20.0
M4_HOLE_DIAMETER = 4.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 30.0
HOLE_COLS = 4
HOLE_ROWS = 2

profile = s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, HEIGHT / 2 - TAB_HEIGHT), (WIDTH / 2 + TAB_WIDTH, HEIGHT / 2 - TAB_HEIGHT), (WIDTH / 2 + TAB_WIDTH, HEIGHT / 2), (WIDTH / 2, HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2)])
body = s3d.extrude("Enclosure", profile, LENGTH)
body = s3d.transform(body, x=-LENGTH / 2, y=-TAB_WIDTH / 2, z=HEIGHT / 2, rx=90, rz=90)
body = s3d.shell(body, WALL_THICKNESS)
body = s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)