import sand3d as s3d

BASE_WIDTH = 95.0
BASE_HEIGHT = 55.0
BASE_THICKNESS = 5.0
LOFT_STEPS = 5
TOP_WIDTH_TARGET = 70.0
TOP_HEIGHT_TARGET = 30.0
CUTOUT_WIDTH = 40.0
CUTOUT_HEIGHT = 20.0
CUTOUT_DEPTH = BASE_THICKNESS - 1.0
HOLE_DIAMETER = 3.0
HOLE_OFFSET = 20.0
CHAMFER_DISTANCE = 0.8

body = s3d.loft("LoftedBase",
    s3d.at(s3d.poly([(-47.5,-27.5),(46.7,-27.5),(47.5,-26.7),(47.5,26.7),(46.7,27.5),(-46.7,27.5),(-47.5,26.7),(-47.5,-26.7)]), z=0),
    s3d.at(s3d.poly([(-35,-15),(34.2,-15),(35,-14.2),(35,14.2),(34.2,15),(-34.2,15),(-35,14.2),(-35,-14.2)]), z=5))
plate = s3d.at(s3d.extrude("TopPlate", s3d.poly([(-35,-15),(34.2,-15),(35,-14.2),(35,14.2),(34.2,15),(-34.2,15),(-35,14.2),(-35,-14.2)]), 1), z=5)
s3d.join(body, plate)
cutout = s3d.at(s3d.extrude("DisplayCutout", s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT), CUTOUT_DEPTH + BASE_THICKNESS), on=s3d.Frame((0, BASE_HEIGHT/2-CUTOUT_DEPTH/2, 0), normal=(0,1,0)))
s3d.cut(body, cutout)