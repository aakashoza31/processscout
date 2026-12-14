import sand3d as s3d
LENGTH = 100
WIDTH = 50
THICKNESS = 15
RECESS_LENGTH = 40
RECESS_DEPTH = 8.5
HOLE_SIZE = 5
CORNER_RADIUS = 10

plate = s3d.extrude("Plate", s3d.poly([(-50, -25), (40, -25), s3d.arc(center=(40, -15), r=10, start=-90, end=0), (50, 15), s3d.arc(center=(40, 15), r=10, start=0, end=90), (40, 25), (-50, 25)]), THICKNESS)
recess_tool = s3d.at(s3d.box("CenterRecess", RECESS_LENGTH, WIDTH, RECESS_DEPTH), z=THICKNESS-RECESS_DEPTH)
s3d.cut(plate, recess_tool)
opening = s3d.at(s3d.box("Opening", HOLE_SIZE, HOLE_SIZE, THICKNESS+2), z=-1)
frames = [s3d.Frame((32.5,-12.5,0)), s3d.Frame((32.5,2.5,0)), s3d.Frame((32.5,17.5,0)), s3d.Frame((12.5,-12.5,0)), s3d.Frame((12.5,17.5,0)), s3d.Frame((-7.5,-12.5,0)), s3d.Frame((-7.5,17.5,0)), s3d.Frame((-27.5,-12.5,0)), s3d.Frame((-27.5,2.5,0)), s3d.Frame((-27.5,17.5,0))]
s3d.cut(plate, s3d.at(opening, on=frames))