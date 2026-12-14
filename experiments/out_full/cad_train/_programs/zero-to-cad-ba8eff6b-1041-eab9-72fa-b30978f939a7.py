import sand3d as s3d

KNOB_DIAMETER = 50.0
KNOB_LENGTH = 30.0
WALL_THICKNESS = 2.0
CENTRAL_HOLE_DIAMETER = 10.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 8.0
CHAMFER_DISTANCE = 0.5

knob = s3d.at(s3d.cylinder("knob", KNOB_DIAMETER, KNOB_LENGTH), z=2)
s3d.hole(knob, CENTRAL_HOLE_DIAMETER)

def add_rib(z):
    rib = s3d.at(s3d.box("rib", RIB_WIDTH, WALL_THICKNESS, RIB_HEIGHT), x=KNOB_DIAMETER / 2, y=-WALL_THICKNESS / 2, z=z)
    s3d.join(knob, rib)

add_rib(0)
add_rib(RIB_SPACING)
add_rib(2 * RIB_SPACING)
add_rib(3 * RIB_SPACING)
s3d.chamfer(knob, CHAMFER_DISTANCE, edges="top")