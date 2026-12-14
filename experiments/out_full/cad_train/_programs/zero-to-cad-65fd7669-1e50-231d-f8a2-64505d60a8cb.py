import sand3d as s3d

HOUSING_LENGTH = 80
HOUSING_WIDTH = 40
HOUSING_HEIGHT = 30
SHAFT_DIAMETER = 15
RIB_WIDTH = 5
RIB_HEIGHT = 8
RIB_SPACING = 12
HOLE_DIAMETER = 4
HOLE_CENTER_RADIUS = 12
CHAMFER_DISTANCE = 1
RIB_COUNT = int(HOUSING_LENGTH // RIB_SPACING)

body = s3d.box("Housing", HOUSING_LENGTH, HOUSING_WIDTH, HOUSING_HEIGHT)

def ribs(side):
    rib = s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT)
    return s3d.at(rib, on=s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(y=side * (HOUSING_WIDTH / 2 + RIB_WIDTH / 2)), z=(HOUSING_HEIGHT - RIB_HEIGHT) / 2)

s3d.join(body, ribs(-1), ribs(1))
s3d.hole(body, SHAFT_DIAMETER, depth=HOUSING_HEIGHT, on=(0, 0))
s3d.hole(body, HOLE_DIAMETER, depth=HOUSING_HEIGHT, on=s3d.ring(3, HOLE_CENTER_RADIUS, start=90))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")