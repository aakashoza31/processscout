import sand3d as s3d

LENGTH = 70.0
MAJOR_DIAMETER = 30.0
MINOR_DIAMETER = 20.0
WALL_THICKNESS = 2.0
RIB_LENGTH = 40.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
SLIDE_HOLE_DIAMETER = 5.0

body = s3d.extrude("elliptical_body", s3d.ellipse(MINOR_DIAMETER, MAJOR_DIAMETER), LENGTH, both=True)
body = s3d.at(body, ry=90, z=MINOR_DIAMETER / 2)
rib = s3d.box("rib", RIB_HEIGHT, RIB_LENGTH, RIB_WIDTH)
rib = s3d.at(rib, x=-(LENGTH / 2 - MINOR_DIAMETER / 2 - RIB_HEIGHT / 2), z=MINOR_DIAMETER / 2)
s3d.join(body, rib)
s3d.hole(body, SLIDE_HOLE_DIAMETER, on=s3d.Frame((-LENGTH / 2, 0, MINOR_DIAMETER / 2), normal=(1, 0, 0)))