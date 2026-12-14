import sand3d as s3d

KNOB_RADIUS = 25.0
KNOB_HEIGHT = 15.0
SHAFT_RADIUS = 7.0
SHAFT_HEIGHT = 10.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 1.0
RIB_COUNT = 8
FILLET_RADIUS = 0.5

inner_radius = KNOB_RADIUS - RIB_THICKNESS / 2
outer_radius = KNOB_RADIUS + RIB_THICKNESS / 2

def rib(on):
    piece = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, KNOB_HEIGHT)
    return s3d.at(piece, on=on, z=0)

knob = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.join(knob, shaft)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, KNOB_HEIGHT), on=s3d.ring(RIB_COUNT, inner_radius + RIB_THICKNESS / 2), z=0)
s3d.join(knob, ribs)
s3d.fillet(knob, FILLET_RADIUS, edges="top")