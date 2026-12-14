import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 40.0
PLATE_THICKNESS = 10.0
CORNER_RADIUS = 5.0
MOUNTING_HOLE_DIA = 6.0
MOUNTING_HOLE_SPACING = 30.0
MOUNTING_HOLE_OFFSET_Y = 5.0
RIB_WIDTH = 5.0
RIB_SPACING = 10.0
RIB_HEIGHT = 2.0
CHAMFER_DISTANCE = 1.0

plate = s3d.extrude("Plate", s3d.poly([
    (-PLATE_WIDTH / 2 - 2.5, -PLATE_HEIGHT / 2 - 2.5),
    (PLATE_WIDTH / 2 - 2.5, -PLATE_HEIGHT / 2 - 2.5),
    (PLATE_WIDTH / 2 - 2.5, PLATE_HEIGHT / 2 - CORNER_RADIUS - 2.5),
    s3d.arc(center=(PLATE_WIDTH / 2 - 2.5, PLATE_HEIGHT / 2 - 2.5), r=CORNER_RADIUS, start=-90, end=180),
    (-PLATE_WIDTH / 2 - 2.5, PLATE_HEIGHT / 2 - 2.5),
]), PLATE_THICKNESS)
s3d.hole(plate, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING).move(y=PLATE_HEIGHT / 2 - MOUNTING_HOLE_OFFSET_Y - 2.5))
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, PLATE_WIDTH - 2 * CORNER_RADIUS, RIB_HEIGHT), on=s3d.grid(1, 3, 0, RIB_SPACING).move(y=-2.5))
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side", angle=89.9)