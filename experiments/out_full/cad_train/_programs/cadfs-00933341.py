import sand3d as s3d

OUTER_DIAMETER = 95.25
INNER_DIAMETER = 92.075
OUTER_HEIGHT = 76.2
BOTTOM_OFFSET = 1.56

cup = s3d.cylinder("ParametricCup", OUTER_DIAMETER, OUTER_HEIGHT)
cavity = s3d.cylinder("cavity", INNER_DIAMETER, OUTER_HEIGHT - BOTTOM_OFFSET)
cavity = s3d.at(cavity, z=BOTTOM_OFFSET)
s3d.cut(cup, cavity)
