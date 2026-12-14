import sand3d as s3d

WIDTH = 50
HEIGHT = 50
LEG = 20
EXTRUSION_HEIGHT = 5
CHAMFER_DISTANCE = 0.5

solid = s3d.extrude("L_chamfered_solid", s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, LEG), (LEG, LEG), (LEG, HEIGHT), (0, HEIGHT)], chamfer=CHAMFER_DISTANCE), EXTRUSION_HEIGHT)
solid = s3d.at(solid, x=-WIDTH / 2, y=-HEIGHT / 2)