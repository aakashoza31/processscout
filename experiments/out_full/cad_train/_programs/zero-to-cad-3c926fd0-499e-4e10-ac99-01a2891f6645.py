import sand3d as s3d
LEG_LENGTH_LONG = 80.0
LEG_LENGTH_SHORT = 50.0
LEG_THICKNESS = 10.0
LEG_WIDTH = 12.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 6.0

outer = s3d.poly([(-40, -25), (40, -25), (40, -15), (-30, -15), (-30, 25), (-40, 25)], chamfer=CHAMFER_SIZE)
bracket = s3d.extrude("bracket", outer, LEG_WIDTH)
inner = s3d.poly([(-38, -23), (38, -23), (38, -17), (-32, -17), (-32, 23), (-38, 23)], chamfer=CHAMFER_SIZE)
cavity = s3d.at(s3d.extrude("cavity", inner, LEG_WIDTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(bracket, cavity)
rib = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_HEIGHT, LEG_WIDTH), x=25, y=-13)
s3d.join(bracket, rib)
s3d.hole(bracket, HOLE_DIAMETER, on=[(-35, -15), (-35, 15), (-30, -20), (30, -20)])