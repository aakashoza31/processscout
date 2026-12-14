import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 40.0
OUTER_DEPTH = 70.0
WALL_THICKNESS = 1.5
NOTCH_WIDTH = 20.0
NOTCH_HEIGHT = 10.0
CHAMFER_DIST = 0.5
OPEN_WIDTH = 30.0
COUNTERSINK_DIA = 4.0
COUNTERSINK_DEPTH = 4.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING = 10.0
HOLE_COUNT = 5
outer = s3d.poly([(-40,-20),(40,-20),(40,20),(20,20),(20,10),(-20,10),(-20,20),(-40,20)])
result = s3d.extrude("result", outer, OUTER_DEPTH)
inner = s3d.poly([(-38.5,-18.5),(38.5,-18.5),(38.5,18.5),(18.5,18.5),(18.5,8.5),(-18.5,8.5),(-18.5,18.5),(-38.5,18.5)])
cavity = s3d.extrude("cavity", inner, OUTER_DEPTH)
result = s3d.cut(result, cavity)
result = s3d.hole(result, COUNTERSINK_DIA, on=s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING, on=s3d.Frame((0,20,15), normal=(0,1,0), up=(0,0,1))))
s3d.chamfer(result, CHAMFER_DIST, edges="bottom", angle=15.0)
