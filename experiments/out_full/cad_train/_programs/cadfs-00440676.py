import sand3d as s3d

OUTER_WIDTH = 199.0
OUTER_HEIGHT = 116.7
OUTER_RADIUS = 9.0
PLATE_DEPTH = 12.0
RECESS_WIDTH = 193.5
RECESS_HEIGHT = 111.3
RECESS_RADIUS = 6.0
RECESS_DEPTH = 3.0
OPENING_WIDTH = 107.5
OPENING_HEIGHT = 92.3
HOLE_DIAMETER = 3.5
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 2.5
EDGE_FILLET = 1.0
EDGE_ANGLE = 35.0

plate = s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_RADIUS), PLATE_DEPTH)
recess = s3d.extrude("Tray recess", s3d.rect(RECESS_WIDTH, RECESS_HEIGHT, r=RECESS_RADIUS), RECESS_DEPTH)
recess = s3d.at(recess, y=0.3, z=PLATE_DEPTH-RECESS_DEPTH)
s3d.cut(plate, recess)
opening = s3d.extrude("Central opening tool", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), PLATE_DEPTH)
opening = s3d.at(opening, y=-6.2)
s3d.cut(plate, opening)
hole_frames = s3d.grid(2, 2, 126.2, 65.65).move(x=1.11, y=0.945)
s3d.hole(plate, HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=hole_frames)
s3d.soften(plate, EDGE_FILLET, angle=EDGE_ANGLE)