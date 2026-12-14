import sand3d as s3d

INNER_DIAMETER = 30.0
OUTER_DIAMETER = 70.0
LENGTH = 60.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
RIB_COUNT = 12
SET_SCREW_DIAMETER = 4.0
SET_SCREW_COUNTERBORE_DIAMETER = 8.0
SET_SCREW_DEPTH = 12.0
SET_SCREW_COUNTERBORE_DEPTH = 6.0
SET_SCREW_OFFSET = 20.0
CHAMFER_WIDTH = 1.0

sleeve = s3d.extrude("Parametric ribbed sleeve", s3d.circle(OUTER_DIAMETER), LENGTH)
s3d.hole(sleeve, INNER_DIAMETER)
s3d.chamfer(sleeve, CHAMFER_WIDTH, edges="top bottom", angle=45)
rib_length = LENGTH - 2 * RIB_SPACING
rib_center_radius = OUTER_DIAMETER / 2 + RIB_HEIGHT / 2 - 0.1
rib = s3d.extrude("rib", s3d.rect(RIB_HEIGHT, RIB_WIDTH), rib_length)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius), z=RIB_SPACING)
s3d.join(sleeve, ribs)
s3d.hole(sleeve, SET_SCREW_DIAMETER, on=s3d.Frame((OUTER_DIAMETER / 2, 0, SET_SCREW_OFFSET), normal=(1, 0, 0)), depth=SET_SCREW_DEPTH, cbore=(SET_SCREW_COUNTERBORE_DIAMETER, SET_SCREW_COUNTERBORE_DEPTH))