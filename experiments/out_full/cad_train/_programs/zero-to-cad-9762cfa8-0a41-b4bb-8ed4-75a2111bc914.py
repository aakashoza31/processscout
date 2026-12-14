import sand3d as s3d
KNOB_LENGTH = 80.0
KNOB_HEIGHT = 20.0
WALL_THICKNESS = 2.0
PIN_DIAMETER = 6.0
PIN_DEPTH = 12.0
RECESS_WIDTH = 12.0
RECESS_HEIGHT = 8.0
RECESS_DEPTH = 6.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.5
RIB_HEIGHT = 4.0
RIB_THICKNESS = 1.5
body = s3d.extrude("Knob", s3d.rect(KNOB_LENGTH, KNOB_HEIGHT, r=FILLET_RADIUS), WALL_THICKNESS, on=s3d.Frame((0, 0, 10), normal=(0,-1,0), up=(0,0,1)))
s3d.hole(body, PIN_DIAMETER, depth=PIN_DEPTH, on=s3d.Frame((0,0,10), normal=(0,-1,0), up=(0,0,1)))
side = s3d.box("Side recess", RECESS_DEPTH, RECESS_WIDTH, RECESS_HEIGHT)
side = s3d.at(side, x=37, y=-1, z=5)
s3d.cut(body, side)
rib = s3d.box("Grip rib", KNOB_LENGTH*0.6, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, y=-1, z=20)
s3d.join(body, rib)