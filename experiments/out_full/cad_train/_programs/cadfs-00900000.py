import sand3d as s3d

OUTER_COORDINATE = 234.67
INNER_COORDINATE = 97.2
EXTRUSION_DEPTH = 254.0
FILLET_RADIUS = 101.6

prism = s3d.extrude("Filleted octagonal prism", s3d.polygon(8, 2 * (OUTER_COORDINATE**2 + INNER_COORDINATE**2)**0.5), EXTRUSION_DEPTH, on=s3d.Frame().turn(rz=22.5))
s3d.fillet(prism, FILLET_RADIUS, edges="bottom")