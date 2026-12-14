import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 8.0
HOLE_RADIUS = 11.0
EDGE_ROUND = 3.0
TEXT_HEIGHT = 10.6
TEXT_RAISE = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.fillet(plate, EDGE_ROUND, edges="all")
s3d.hole(plate, HOLE_RADIUS * 2)
left_text = s3d.at(s3d.extrude("H.B", s3d.text("H.B", TEXT_HEIGHT), TEXT_RAISE), x=-24.0, y=-1.0, z=PLATE_THICKNESS)
right_text = s3d.at(s3d.extrude("218", s3d.text("218", TEXT_HEIGHT), TEXT_RAISE), x=16.0, y=7.0, z=PLATE_THICKNESS)
s3d.join(plate, left_text, right_text)