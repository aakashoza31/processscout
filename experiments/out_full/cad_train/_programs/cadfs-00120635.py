import sand3d as s3d
OUTER_WIDTH = 3048
OUTER_HEIGHT = 1422.4
OUTER_DEPTH = 101.6
RECESS_WIDTH = 2438.4
RECESS_HEIGHT = 1066.8
RECESS_DEPTH = 50.8
plate = s3d.box("ParametricRecessedPlate", OUTER_WIDTH, OUTER_HEIGHT, OUTER_DEPTH)
cavity = s3d.at(s3d.extrude("recess_tool", s3d.rect(RECESS_WIDTH, RECESS_HEIGHT), RECESS_DEPTH), z=OUTER_DEPTH - RECESS_DEPTH)
s3d.cut(plate, cavity)