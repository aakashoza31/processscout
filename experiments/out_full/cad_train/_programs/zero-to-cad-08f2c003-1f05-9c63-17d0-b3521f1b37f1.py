import sand3d as s3d
OUTER_D = 80.0
INNER_D = 70.0
HEIGHT = 30.0
WALL = (OUTER_D - INNER_D) / 2
FILLET_R = 2.0
CHAMFER_D = 1.0
RECESS_WIDTH = 20.0
RECESS_DEPTH = 8.0
RECESS_HEIGHT = 15.0
body = s3d.cylinder("body", OUTER_D, HEIGHT)
cavity = s3d.extrude("cavity", s3d.circle(INNER_D), HEIGHT - 2 * WALL)
cavity = s3d.at(cavity, z=WALL)
s3d.cut(body, cavity)
recess = s3d.box("recess", RECESS_DEPTH + 1.0, RECESS_WIDTH, RECESS_HEIGHT)
recess = s3d.at(recess, x=OUTER_D / 2 - (RECESS_DEPTH + 1.0) / 2)
s3d.cut(body, recess)
s3d.fillet(body, FILLET_R, edges="top")
s3d.chamfer(body, CHAMFER_D, edges="bottom")