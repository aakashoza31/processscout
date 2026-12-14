import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_DEPTH = 50.0
PLATE_THICK = 8.0
CHAMFER = 0.5
RIB_WIDTH = 6.0
RIB_THICK = 2.0
RIB_HEIGHT = 3.0
RIB_SPACING = 30.0
BLIND_HOLE_DIA = 5.0
BLIND_HOLE_DEPTH = 6.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER), PLATE_THICK)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICK, RIB_HEIGHT), on=s3d.grid(2, 1, RIB_SPACING), z=PLATE_THICK)
s3d.join(plate, ribs)
s3d.hole(plate, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=(0, 0))