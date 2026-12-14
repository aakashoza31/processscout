import sand3d as s3d

MAIN_DIAMETER = 40
KNOB_LENGTH = 30
RIB_HEIGHT = 25
RIB_THICKNESS = 4
CHAMFER_SIZE = 1

body = s3d.cylinder("Knob", MAIN_DIAMETER, KNOB_LENGTH)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, KNOB_LENGTH), on=s3d.grid(2, 1, MAIN_DIAMETER - RIB_THICKNESS))
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")