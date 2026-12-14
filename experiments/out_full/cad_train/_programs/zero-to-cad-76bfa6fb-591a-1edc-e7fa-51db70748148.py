import sand3d as s3d
import math
BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 50.0
BASE_THICKNESS = 5.0
TOTAL_HEIGHT = 60.0
TAPER_FACTOR = 0.9
LOFT_STEP = 10.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 20.0
RIB_SPACING = 12.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_EDGE_MARGIN = 10.0
def rib(z):
    return s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=BRACKET_WIDTH/2+RIB_THICKNESS/2-RIB_THICKNESS*0.25-1.5, z=z)
body = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), BASE_THICKNESS, on=s3d.Frame((0,-1.5,0)))
body = s3d.join(body, s3d.extrude("tier1", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), LOFT_STEP, taper=math.degrees(math.atan((BRACKET_LENGTH*(1-TAPER_FACTOR)/2)/LOFT_STEP)), on=s3d.Frame((0,-1.5,BASE_THICKNESS))))
body = s3d.join(body, s3d.extrude("tier2", s3d.rect(BRACKET_LENGTH*TAPER_FACTOR, BRACKET_WIDTH*TAPER_FACTOR), LOFT_STEP, taper=math.degrees(math.atan((BRACKET_LENGTH*TAPER_FACTOR*(1-TAPER_FACTOR)/2)/LOFT_STEP)), on=s3d.Frame((0,-1.5,15))))
body = s3d.join(body, s3d.extrude("tier3", s3d.rect(BRACKET_LENGTH*TAPER_FACTOR**2, BRACKET_WIDTH*TAPER_FACTOR**2), LOFT_STEP, taper=math.degrees(math.atan((BRACKET_LENGTH*TAPER_FACTOR**2*(1-TAPER_FACTOR)/2)/LOFT_STEP)), on=s3d.Frame((0,-1.5,25))))
body = s3d.join(body, s3d.extrude("tier4", s3d.rect(BRACKET_LENGTH*TAPER_FACTOR**3, BRACKET_WIDTH*TAPER_FACTOR**3), LOFT_STEP, taper=math.degrees(math.atan((BRACKET_LENGTH*TAPER_FACTOR**3*(1-TAPER_FACTOR)/2)/LOFT_STEP)), on=s3d.Frame((0,-1.5,35))))
body = s3d.join(body, s3d.extrude("tier5", s3d.rect(BRACKET_LENGTH*TAPER_FACTOR**4, BRACKET_WIDTH*TAPER_FACTOR**4), LOFT_STEP, taper=math.degrees(math.atan((BRACKET_LENGTH*TAPER_FACTOR**4*(1-TAPER_FACTOR)/2)/LOFT_STEP)), on=s3d.Frame((0,-1.5,45))))
body = s3d.join(body, rib(BASE_THICKNESS), rib(BASE_THICKNESS+RIB_SPACING), rib(BASE_THICKNESS+2*RIB_SPACING), rib(BASE_THICKNESS+3*RIB_SPACING), rib(BASE_THICKNESS+4*RIB_SPACING))
s3d.hole(body, BOLT_HOLE_DIAMETER, on=s3d.grid(2, 2, BRACKET_LENGTH-2*BOLT_EDGE_MARGIN, BRACKET_WIDTH-2*BOLT_EDGE_MARGIN).move(y=-1.5))