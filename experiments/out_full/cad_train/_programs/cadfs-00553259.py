import sand3d as s3d

BASE_WIDTH = 200.0
BASE_DEPTH = 200.0
BASE_HEIGHT = 195.0
RAISED_HEIGHT = 10.0
CENTRAL_LENGTH = 125.0
CENTRAL_WIDTH = 27.0
PLATE_LENGTH = 75.0
PLATE_WIDTH = 12.0
SMALL_PLATE_LENGTH = 22.0
SMALL_PLATE_WIDTH = 12.0
BEVEL_RADIUS = 3.5

main = s3d.box("MainSolid", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
bar = s3d.extrude("CentralRoundedBar", s3d.slot(CENTRAL_LENGTH, CENTRAL_WIDTH), RAISED_HEIGHT)
bar = s3d.at(bar, x=0, y=25, z=BASE_HEIGHT)
s3d.join(main, bar)

plate_a = s3d.at(s3d.box("DiagonalPlateA", PLATE_LENGTH, PLATE_WIDTH, RAISED_HEIGHT), x=-48, y=-38, z=BASE_HEIGHT, rz=-15)
plate_b = s3d.at(s3d.box("DiagonalPlateB", PLATE_LENGTH, PLATE_WIDTH, RAISED_HEIGHT), x=48, y=-38, z=BASE_HEIGHT, rz=15)
s3d.join(main, plate_a, plate_b)

tabs = s3d.at(s3d.box("RaisedTab", SMALL_PLATE_LENGTH, SMALL_PLATE_WIDTH, RAISED_HEIGHT), on=[s3d.Frame((-45, 32, BASE_HEIGHT), up=(0, 1, 0)), s3d.Frame((45, 32, BASE_HEIGHT), up=(0, 1, 0)), s3d.Frame((-42, -4, BASE_HEIGHT), up=(0, 1, 0)), s3d.Frame((42, -4, BASE_HEIGHT), up=(0, 1, 0))])
s3d.join(main, tabs)

fin_left = s3d.at(s3d.box("CentralFinLeft", 7.0, 25.0, RAISED_HEIGHT), x=-18, y=35, z=BASE_HEIGHT, rz=20)
fin_right = s3d.at(s3d.box("CentralFinRight", 7.0, 25.0, RAISED_HEIGHT), x=18, y=35, z=BASE_HEIGHT, rz=-20)
s3d.join(main, fin_left, fin_right)
s3d.chamfer(main, BEVEL_RADIUS, angle=30)