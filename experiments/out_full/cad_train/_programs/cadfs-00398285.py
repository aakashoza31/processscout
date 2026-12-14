import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_HEIGHT = 42.0
PLATE_THICKNESS = 2.0
CORNER_RADIUS = 10.0
RELIEF_HEIGHT = 2.0
HOLE_DIAMETER = 5.5
HOLE_X = -19.31
HOLE_Y = 0.0
TEXT_SIZE = 5.8
TEXT_EXTRUSION = RELIEF_HEIGHT
TEXT_X = -17.0
TEXT_Y = 13.0

plate = s3d.extrude("HOPE plaque", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))
horse = s3d.extrude("raised horse", s3d.poly([(-4.0,-10.8),(3.4,-10.2),(9.4,-1.9),(17.3,-3.5),(25.0,-10.4),(28.0,3.2),(19.0,8.5),(13.2,18.8),(10.0,18.3),(5.6,9.2),(-6.2,3.0)]), RELIEF_HEIGHT, on=s3d.Frame((0.0,1.0,PLATE_THICKNESS)))
s3d.join(plate, horse)
lettering = s3d.extrude("HOPE lettering", s3d.text("HOPE", TEXT_SIZE), TEXT_EXTRUSION, on=s3d.Frame((TEXT_X, TEXT_Y, PLATE_THICKNESS)))
s3d.join(plate, lettering)