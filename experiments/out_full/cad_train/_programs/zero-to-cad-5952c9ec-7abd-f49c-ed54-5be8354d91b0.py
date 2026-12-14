import sand3d as s3d
LENGTH = 80.0
WEB_HEIGHT = 30.0
FLANGE_WIDTH = 55.0
FLANGE_THICKNESS = 6.0
WEB_THICKNESS = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_OFFSET = 10.0
RELIEF_DEPTH = 4.0
RELIEF_WIDTH = 10.0
BASE_THICKNESS = 4.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 20.0
rail = s3d.extrude("Rail", s3d.poly([(-WEB_THICKNESS/2,0),(WEB_THICKNESS/2,0),(WEB_THICKNESS/2,WEB_HEIGHT),(FLANGE_WIDTH/2,WEB_HEIGHT),(FLANGE_WIDTH/2,WEB_HEIGHT+FLANGE_THICKNESS),(-FLANGE_WIDTH/2,WEB_HEIGHT+FLANGE_THICKNESS),(-FLANGE_WIDTH/2,WEB_HEIGHT),(-WEB_THICKNESS/2,WEB_HEIGHT)]), LENGTH)
rail = s3d.at(rail, y=-13.5, z=40)
rail = s3d.fillet(rail, FILLET_RADIUS, edges="side")
rail = s3d.chamfer(rail, CHAMFER_DIST, edges="top bottom")
base = s3d.at(s3d.box("Base", FLANGE_WIDTH, BASE_THICKNESS, LENGTH), y=-15.5)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, LENGTH), y=-20)
rail = s3d.join(rail, base, rib)
notch = s3d.at(s3d.box("Relief", RELIEF_WIDTH, FLANGE_WIDTH, RELIEF_DEPTH + CHAMFER_DIST), y=-13.5, z=42)
rail = s3d.cut(rail, notch, s3d.at(s3d.copy(notch), z=118))
s3d.hole(rail, HOLE_DIAMETER, on=s3d.grid(1, 4, 0, HOLE_SPACING).move(y=1.5, z=50))