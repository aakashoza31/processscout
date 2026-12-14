import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
SENSOR_CUT_WIDTH = 30.0
SENSOR_CUT_HEIGHT = 20.0
SENSOR_CUT_Y_OFFSET = 0.0
CABLE_SLOT_WIDTH = 10.0
CABLE_SLOT_HEIGHT = 15.0
CABLE_SLOT_Y_OFFSET = -20.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 55.0
RIB_THICKNESS = 3.0
RIB_SPACING = 15.0
RIB_OFFSET = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0
EDGE_CHAMFER = 0.4

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS), x=1.25, z=3.0)
sensor_tool = s3d.at(s3d.extrude("Sensor opening tool", s3d.rect(SENSOR_CUT_WIDTH, SENSOR_CUT_HEIGHT), PLATE_THICKNESS + RIB_THICKNESS + 2.0), x=1.25, z=1.0)
cable_tool = s3d.at(s3d.extrude("Cable slot tool", s3d.rect(CABLE_SLOT_WIDTH, CABLE_SLOT_HEIGHT), PLATE_THICKNESS + RIB_THICKNESS + 2.0), x=1.25, y=CABLE_SLOT_Y_OFFSET, z=1.0)
s3d.cut(plate, sensor_tool, cable_tool)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top bottom")

def add_rib(x):
    rib = s3d.at(s3d.box("Underside rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=x, y=-RIB_OFFSET)
    s3d.join(plate, rib)

add_rib(-38.75)
add_rib(-23.75)
add_rib(-8.75)
add_rib(6.25)
add_rib(21.25)
add_rib(36.25)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=1.25, z=PLATE_THICKNESS + RIB_THICKNESS))