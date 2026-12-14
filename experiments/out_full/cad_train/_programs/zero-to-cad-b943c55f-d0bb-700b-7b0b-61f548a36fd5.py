import sand3d as s3d
import math

INLET_DIA = 30.0
OUTLET_DIA = 60.0
BODY_LEN = 80.0
WALL_THK = 4.0
VENT_DIA = 10.0
VENT_POS = 40.0
VENT_ANGLE = 45.0
FLANGE_DIA = 80.0
FLANGE_THK = 8.0
CHAMFER_SZ = 2.0
FILLET_SZ = 3.0
SEAT_DIA = 20.0
SEAT_THK = 2.5
RIB_THK = 3.0
RIB_HEIGHT = 20.0

body = s3d.extrude("body", s3d.circle(INLET_DIA), BODY_LEN, taper=-math.degrees(math.atan((OUTLET_DIA-INLET_DIA)/(2*BODY_LEN))))
body = s3d.at(body, x=0, y=0)
cavity = s3d.extrude("cavity", s3d.circle(INLET_DIA-2*WALL_THK), BODY_LEN-WALL_THK+WALL_THK, taper=-math.degrees(math.atan(((OUTLET_DIA-2*WALL_THK)-(INLET_DIA-2*WALL_THK))/(2*(BODY_LEN-WALL_THK+WALL_THK)))))
s3d.cut(body, s3d.at(cavity, z=WALL_THK))
flange = s3d.at(s3d.cylinder("flange", FLANGE_DIA, FLANGE_THK), z=BODY_LEN)
s3d.join(body, flange)
s3d.hole(body, SEAT_DIA, depth=SEAT_THK, on=s3d.Frame((0,0,WALL_THK)))
rib = s3d.at(s3d.box("rib", RIB_THK, RIB_HEIGHT, BODY_LEN-2*WALL_THK), x=INLET_DIA/2+WALL_THK+RIB_THK/2, z=WALL_THK)
s3d.join(body, rib)
vent = s3d.at(s3d.cylinder("vent", VENT_DIA, OUTLET_DIA), z=VENT_POS, rx=0, ry=90, rz=VENT_ANGLE)
s3d.cut(body, vent)