import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 60
PLATE_THICKNESS = 8
RIB_WIDTH = 8
RIB_THICKNESS = 6
RIB_HEIGHT = 30
RIB_LENGTH = 40
CENTRAL_HOLE_DIAMETER = 20
CHAMFER_DISTANCE = 1

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)

rib_bottom = PLATE_THICKNESS - (PLATE_THICKNESS / 2 - RIB_THICKNESS / 4) - RIB_THICKNESS / 2

def rib(name, width, depth, x, y):
    return s3d.at(s3d.box(name, width, depth, RIB_THICKNESS), x=x, y=y, z=rib_bottom)

x_edge = PLATE_LENGTH / 2 + RIB_WIDTH / 2
y_edge = PLATE_WIDTH / 2 + RIB_WIDTH / 2
ribs = [
    rib("VerticalPX", RIB_WIDTH, RIB_HEIGHT, x_edge, 0),
    rib("HorizontalPX", RIB_LENGTH, RIB_WIDTH, x_edge + RIB_WIDTH / 2 + RIB_LENGTH / 2, RIB_HEIGHT / 2),
    rib("VerticalNX", RIB_WIDTH, RIB_HEIGHT, -x_edge, 0),
    rib("HorizontalNX", RIB_LENGTH, RIB_WIDTH, -x_edge - RIB_WIDTH / 2 - RIB_LENGTH / 2, RIB_HEIGHT / 2),
    rib("VerticalPY", RIB_HEIGHT, RIB_WIDTH, 0, y_edge),
    rib("HorizontalPY", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT / 2, y_edge + RIB_WIDTH / 2 + RIB_LENGTH / 2),
    rib("VerticalNY", RIB_HEIGHT, RIB_WIDTH, 0, -y_edge),
    rib("HorizontalNY", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT / 2, -y_edge - RIB_WIDTH / 2 - RIB_LENGTH / 2),
]
s3d.join(plate, ribs)