import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
SPLINE_PEAK = 10.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 2
HOLE_COLS = 4
CHAMFER_SIZE = 0.5
BOSS_WIDTH = PLATE_LENGTH * 0.3
BOSS_HEIGHT = PLATE_WIDTH * 0.3
BOSS_EXTRUDE = PLATE_THICKNESS / 2

plate = s3d.transform(s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), x=-6, y=-3.75)
cut_profile = s3d.poly([
    (-46, 21.25), (-46, 11.25),
    s3d.spline([(34, 11.25), (14, 16.25), (-6, 6.25), (-26, 16.25)]),
    (34, 21.25), (-46, 21.25),
])
cut_tool = s3d.transform(s3d.extrude("SplineCut", cut_profile, PLATE_THICKNESS * 3), z=-PLATE_THICKNESS)
s3d.cut(plate, cut_tool)
boss = s3d.transform(s3d.box("Boss", BOSS_WIDTH, BOSS_HEIGHT, BOSS_EXTRUDE), x=34, y=21.25)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, PLATE_LENGTH / (HOLE_COLS + 1), PLATE_WIDTH / (HOLE_ROWS + 1)).move(x=-6, y=-3.75))
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=10)
